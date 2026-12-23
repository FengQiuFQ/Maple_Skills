---
name: phone-resume-kernelsu-manager-task
description: 面向 KernelSU 管理器（me.weishu.kernelsu）的续做流程：重新进入上次中断的功能页面，滚动定位目标条目 {{target_entry}}，进入详情执行 {{desired_action}}（如开关切换或按钮确认），再滚动列表复核状态与剩余未处理项，避免重复执行已完成的步骤。
metadata:
  type: phone
  trigger: 用户说“继续中断的任务/接着上次没做完的操作/把刚才没弄完的弄完”，且上下文指向 KernelSU 管理器中的模块或应用配置。
  packages: me.weishu.kernelsu
  title: 在 KernelSU 管理器中继续未完成的操作
  scenario: other
---

## Entry
从桌面、应用列表或最近任务打开 KernelSU 管理器（me.weishu.kernelsu），停留在上次中断时所在的功能页面。

## Steps
1. 打开或切回 KernelSU 管理器（me.weishu.kernelsu），点按当前页面的列表/入口容器控件（View），进入上次中断的功能页面。
2. 在该页面向下滚动一屏，浏览条目列表并确认已完成的进度。
3. 继续向下滚动，直到目标条目 {{target_entry}} 出现在可见区域。
4. 点按 {{target_entry}} 所在的列表项容器控件（View），进入其详情或配置界面。
5. 在详情界面点按目标操作控件（开关或按钮），执行 {{desired_action}}。
6. 点按确认或返回控件，提交本次操作并回到列表页面。
7. 向下滚动列表，复核 {{target_entry}} 的状态是否已按预期更新。
8. 继续向下滚动，检查是否还有 {{remaining_items}} 等未处理条目。
9. 滚动到列表末尾，确认没有遗留的中断项、失败提示或待确认弹窗，然后结束或交还用户。

## Pitfalls
该应用依赖 root 授权，未授权时页面可能为空或不可操作；界面以列表容器（View）为主，缺少可读文本时只能靠控件类型与相对位置定位，容易点错行；开关类控件误触会立刻改变模块或授权状态，可能需要重启才生效；中断前的临时选择可能已丢失，必须先滚动确认当前状态再动手，不要盲目重复点击；长列表滚动存在惯性与懒加载，滚动后需停顿再判断；对不可逆或影响系统启动的操作不要自行确认。

## Done when
{{target_entry}} 的状态与 {{desired_action}} 预期一致，列表滚动复核后没有剩余待处理项，也没有错误、失败或权限不足提示。

## Hand back when
出现 root 授权/超级用户请求弹窗、需要登录或身份验证、需要输入密码或验证码、需要付费或订阅、提示必须重启设备或刷写分区、目标条目状态无法判断、或出现不可逆操作的二次确认时，立即停止并交还用户处理。
