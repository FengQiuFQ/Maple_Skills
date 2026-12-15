package io.github.mangi.eta.agent.skill

import io.github.mangi.eta.data.db.EtaDatabase
import io.github.mangi.eta.data.library.LibraryIndex
import io.github.mangi.eta.data.library.LibraryJson
import io.github.mangi.eta.data.library.SkillDocument
import java.io.ByteArrayOutputStream
import java.io.File
import java.security.MessageDigest
import java.util.zip.ZipEntry
import java.util.zip.ZipOutputStream
import org.json.JSONArray
import org.json.JSONObject
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Rule
import org.junit.Test
import org.junit.rules.TemporaryFolder
import org.junit.runner.RunWith
import org.robolectric.RobolectricTestRunner
import org.robolectric.RuntimeEnvironment
import org.robolectric.annotation.Config

/** Compiled inside the pinned, unmodified Maple Code application test module in CI. */
@RunWith(RobolectricTestRunner::class)
@Config(sdk = [36])
class CommunityCatalogCompatibilityTest {
    @get:Rule
    val temporaryFolder = TemporaryFolder()

    @Test
    fun everyCatalogPackageParsesInstallsLoadsResourcesAndSupportsDirectReferences() {
        val root = File(requireNotNull(System.getenv("MAPLE_CATALOG_ROOT")))
        val index = LibraryJson.decodeFromString(
            LibraryIndex.serializer(),
            File(root, "compatibility-index.json").readText(),
        )
        assertEquals(1, index.schema)
        assertEquals("skills", index.kind)
        assertEquals(index.count, index.items.size)
        assertTrue("The catalog must not be empty", index.items.isNotEmpty())
        assertEquals(index.items.size, index.items.map { it.id }.toSet().size)

        // Authors may publish the same slug. Validate each author's selectable packages independently.
        index.items.groupBy { it.author }.forEach { (author, items) ->
            EtaDatabase.closeForTests()
            RuntimeEnvironment.getApplication().deleteDatabase("eta.db")
            val installedRoot = temporaryFolder.newFolder(author, "skills")
            val service = SkillIndexService(RuntimeEnvironment.getApplication(), installedRoot)
            service.listSkillsForManagement()
            val installer = SkillPackageInstaller(installedRoot, service)
            val loader = SkillLoader(installedRoot, service)
            val reader = SkillResourceReader(installedRoot)

            items.forEach { item ->
                val packageRoot = File(root, item.path)
                val files = item.files.map { file ->
                    val bytes = File(packageRoot, file.path).readBytes()
                    assertEquals("${item.id}/${file.path}: size", file.size, bytes.size.toLong())
                    assertEquals("${item.id}/${file.path}: digest", file.sha256, sha256(bytes))
                    SkillDocument.UploadFile(file.path, bytes)
                }
                assertEquals(item.size, files.sumOf { it.bytes.size.toLong() })
                assertNull("${item.id}: library validation", SkillDocument.validatePackage(item.slug, files))
                val header = SkillDocument.parseHeader(File(packageRoot, "SKILL.md").readText())
                assertEquals(item.slug, header.name)
                assertEquals(item.name, header.title ?: header.name)
                assertEquals(item.description, header.description)
                assertEquals(item.scenario, header.scenario)
                assertEquals(item.tags, header.tags)

                val archive = ByteArrayOutputStream().also { output ->
                    ZipOutputStream(output).use { zip ->
                        files.forEach { file ->
                            zip.putNextEntry(ZipEntry(file.path))
                            zip.write(file.bytes)
                            zip.closeEntry()
                        }
                    }
                }.toByteArray()
                val result = installer.installLocalZip(openStream = { archive.inputStream() })
                assertTrue("${item.id}: installation returned $result", result is SkillInstallResult.Success)
                val entry = service.listInstalledSkills().single { it.id == item.slug }
                assertTrue("${item.id}: enabled", entry.enabled)
                assertEquals("${item.id}: source", "user", entry.source)
                assertEquals(item.description, entry.description)
                assertTrue("${item.id}: runtime compatibility", SkillCompatibilityChecker.evaluate(entry).available)

                val parsed = requireNotNull(SkillParser.parseSkillFile(File(entry.skillFilePath)))
                assertEquals(item.slug, parsed.frontmatter["name"])
                assertEquals(item.description, parsed.frontmatter["description"])
                val resolved = loader.load(entry, "catalog compatibility test")
                assertNotNull("${item.id}: body loading", resolved)
                assertEquals(parsed.body, requireNotNull(resolved).bodyMarkdown)
                assertTrue("${item.id}: non-empty body", resolved.bodyMarkdown.isNotBlank())

                val resourceList = reader.listResources(entry) as SkillResourceListResult.Success
                assertEquals(item.files.map { it.path }.sorted(), resourceList.resources.map { it.relativePath }.sorted())
                files.forEach { file ->
                    assertEquals(file.bytes.toList(), File(entry.rootPath, file.path).readBytes().toList())
                    if (File(file.path).extension in textExtensions) {
                        val resource = reader.readText(entry, file.path)
                        assertTrue("${item.id}/${file.path}: resource read $resource", resource is SkillResourceReadResult.Success)
                        assertEquals(file.bytes.toString(Charsets.UTF_8), (resource as SkillResourceReadResult.Success).text)
                    }
                }

                // Exercise the exact three public input forms, not a copy of their parsing regex.
                listOf("/${entry.id}", "/skill:${entry.id}", SkillReferenceProjection.reference(entry.id)).forEach { reference ->
                    val projection = SkillReferenceProjection(SkillContext(installedSkills = listOf(entry))) {
                        loader.load(it, "explicit reference")
                    }
                    projection.bind("catalog-message", "$reference summarize the workflow")
                    val message = JSONObject()
                        .put("role", "user")
                        .put("_eta_message_id", "catalog-message")
                        .put("content", "$reference summarize the workflow")
                    val projected = projection.project(JSONArray().put(message)).getJSONObject(0).getString("content")
                    assertTrue("${item.id}: $reference", projected.contains(resolved.bodyMarkdown.take(512)))
                }
                println("CATALOG_COMPATIBILITY_OK ${item.id} files=${files.size}")
            }
            EtaDatabase.closeForTests()
        }
    }

    private fun sha256(bytes: ByteArray): String = MessageDigest.getInstance("SHA-256")
        .digest(bytes).joinToString("") { "%02x".format(it) }

    private val textExtensions = setOf("md", "txt", "json", "yaml", "yml", "py", "sh", "js", "ts", "html", "css", "xml", "ipynb", "svg")
}
