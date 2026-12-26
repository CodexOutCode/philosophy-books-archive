# 可视化工具候选：只核官方文档与许可

### JSON Canvas 1.0

- [官方规范](https://jsoncanvas.org/spec/1.0/)：顶层nodes与edges；节点可为文字、文件、链接、组，含坐标与尺寸；文件使用.canvas扩展名。[官方主页](https://jsoncanvas.org/)声明格式及其站点资源为MIT，并允许其他工具实现。
- 编辑建议：适合可移动批注卡、原典页码与来源节点；可作为Obsidian等支持工具的交换格式。格式开放不等于每个使用它的应用都开源。

### Mermaid

- [官方介绍](https://mermaid.js.org/intro/)：文本定义生成图形。[官方LICENSE](https://github.com/mermaid-js/mermaid/blob/develop/LICENSE)为MIT。
- 编辑建议：适合仓库内可diff的章节总览及少量关系边；复杂30观点网宜分章节，不把全部节点塞进一张难读图。宿主渲染版本另验，本次未运行渲染。

### Cytoscape.js

- [官方文档](https://js.cytoscape.org/)提供节点／边JSON、样式与交互图能力，并声明核心MIT许可；[LICENSE](https://github.com/cytoscape/cytoscape.js/blob/unstable/LICENSE)。
- 编辑建议：需要过滤“支持／限制／未检验”、按来源定位和互动探索时适合；复杂度高于静态Mermaid，须单独锁版本、保留许可和测试。此次只读文档，未安装、下载或执行其代码。

**推荐组合**：先维护一个不依赖图形库的观点与证据JSON作为唯一事实源，再生成Mermaid总览和.canvas批注工作台；真正需要浏览器交互时再接Cytoscape.js。此为本稿的工程／编辑建议，不是上述软件官方提出的方案。


## 本轮实际选择
主事实源为annotations.json与类型化argument-network-complete.json；本轮用已安装Graphviz输出SVG、ReportLab输出可视化PDF，另导出JSON Canvas。Mermaid/Cytoscape.js仅研究官方候选，并未安装运行其源码，不能把候选考察称功能测试成功。SVG、DOT、JSON与.canvas是可编辑文件；PDF主要用于阅读。
