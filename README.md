# BloodlineUI

An independent native design system for Blood desktop apps. 25 interaction scenarios, 85 purpose-built designs, light and dark appearance, and a native interactive component studio. MIT licensed.

BloodlineUI 是面向桌面应用的原创 Blood 原生设计系统。使用 Blood 0.0.24 官方标准 UI API 构建，不依赖 WebView、前端框架或第三方组件库。

## 启动组件工作室 / Run the studio

Prerequisites: [Blood 0.0.24](https://github.com/anomalyco/blood/releases/tag/v0.0.24), Python 3 and native UI build tools for the platform. The verified host is macOS.

```sh
git clone https://github.com/boomytc/BloodlineUI.git
cd BloodlineUI
./start.sh
./start.sh --list-scenes
mkdir -p artifacts
./start.sh --scene pattern:feedback-counter --dark --snap artifacts/counter.png
```

默认使用本机已校验的 Blood 0.0.24 编译器；可通过 `BLOOD=/absolute/path/blood` 指向同版本工具链。首次执行可运行 `blood pkg lock` 拉取官方依赖。主题、示例状态、数据与回调由调用方持有。组件不自行进行文件、模型、网络或终端操作；这些能力由宿主应用明确接线。

## 同一场景对照

在包含本地提交 `464f64e` 的仓库中，依次运行以下命令。关闭旧版后即可打开新版。也可以给两条命令传入相同的 `--width 640` 或 `--dark`。

```sh
./scripts/before.sh --scene pattern:data-record-columns
./start.sh --scene pattern:data-record-columns
```

旧版通过 `git archive` 从本地提交构建，临时源码和包缓存随进程退出清理。新版在 960 点起显示固定侧栏，点击大类进入目录，点击右侧箭头独立展开或收起。当前分组收起后，点击高亮父项可重新显示当前示例。可切换到 `pattern:data-history-trend` 选取折线上的一天，或到 `pattern:flow-active-queue` 取消、重试并核验输出名。[布局与复验记录](docs/grid.md)

## 使用组件

`packages/kit` 是可独立消费的 Git 包，`gallery` 是组件工作室，并非运行时依赖。参照各公开函数、目录及画廊效果选择合适的组件组合。通过场景语义选择不同交互设计，而不是靠装饰风格决定。

在独立应用目录运行：

```sh
python3 /absolute/path/BloodlineUI/scripts/manifest.py sample --public > package.blood
export BLOOD_DB="$(mktemp -d)/store"
blood pkg lock
blood load .
blood check
blood build -o demo
```

`--public` 使用 GitHub 仓库和当前 checkout 的准确提交。使用未推送的本地提交时，省略 `--public`，并仅对已核验的本地 Git 来源设置 `BLOOD_PKG_ALLOW_LOCAL=1`。

将以下示例保存为 `main.blood`。

```blood
namespace sample

@derive(Copy)
priv enum Msg { Save }

@derive(Copy)
priv struct Model { saved: bool = false }

priv fn draw(s: Model, mut v: ui.View<Msg>) {
    let t = bloodlineui.theme(false)
    v.col("editor", ui.Box { pad: ui.Insets.all(24.0), gap: 12.0 }) { mut v =>
        bloodlineui.heading(mut v, "title", "Document", t, 24.0)
        bloodlineui.action_pair(mut v, "save", ["Save draft", "Saved"], s.saved,
            t, bloodlineui.Action { kind: .Primary, disabled: s.saved }, .Save)
    }
}

priv fn on(mut s: Model, move _msg: Msg, mut _cmds: ui.Cmds<Msg>) {
    s.saved = true
}

pub fn main() -> u8 {
    provide { ui.WindowHost } { ui.app.run("Sample", 540.0, 360.0, Model {}, draw, on) }
}
```

- [组件场景目录](docs/catalog.md)（[JSON](docs/catalog.json)）
- [设计与交互准则](docs/design.md)
- [本地验收记录](docs/acceptance.md)

Blood 仍处于早期阶段；本库首先在 macOS 原生渲染及独立调用场景验证，其他平台不作未经实测的承诺。源代码以 MIT 许可公开；依赖保留各自许可。
