# 异文登记的离线验证说明｜schema 0.3

在项目根目录运行：`python3 05-audit/validate_variant_register.py`。不依赖第三方库，不访问网络，不更改文件。

## 2026-10-28 新证据

已通过网站的第一部分分章 PDF **肉眼核对1786第二版印页13、14、15、16、17**（另看了12页），所以 V-003、V-004、V-005 现在可标 `verification.facsimile_1786="checked"`；每条都保存确切 PDF URL、印页、PDF索引、短语和检查日期。`verification.facsimile_1785` 仍为 `not_checked`，而 `two_edition_facsimile_collation_completed` 仍为 `false`。

校验器结构性检查上述字段；它不能自动读懂古德文字形，不能证明版本差异的哲学意义，也不能代替另一个学者独立审阅。转录级与影像级证据不得混写。

**负例要求**：若把未核的1785状态改成 checked、把V-003的PDF页改成14、或把任一非三条记录标为1786影像checked，静态检查应失败。需要升级证明范围时应提交原始证据和对应的代码变更；不得绕过安全状态。

当前未新建GitHub Actions，也没有声称远端CI已运行。