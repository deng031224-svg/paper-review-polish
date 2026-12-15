# 论文综述润色 Skill｜Paper Review Polish

一个可复制到 Codex 项目中使用的 Agent Skill。支持中英文综述稿；附植物科学证据模板和公开综述的写作案例。**核心规则：正文禁止防御性写作，证据表达仍须准确。** 不替作者编造引用，也不自动投稿。

## 使用

1. 解压后将仓库内容上传到 GitHub 新仓库，保留隐藏目录 `.agents`。也可以把 `.agents/skills/paper-review-polish/` 整个文件夹复制到现有论文仓库的同一位置。不要只上传 ZIP 或单独复制 `SKILL.md`，配套参考资料和检查脚本也在目录中。
2. 在 Codex 中打开或克隆该仓库，从仓库根目录启动一个会话。Codex 项目级技能放在 `.agents/skills/`。见 [OpenAI 的 Codex Skills 文档](https://developers.openai.com/codex/skills)。
3. 在提示词中写：

   ```text
   使用 $paper-review-polish 润色下面这段综述。研究对象保持“药用植物”，
   保留已给参考文献，区分直接效应和微生物介导效应，只给可入稿正文。
   [正文]
   ```

要新建 GitHub 仓库并用 Git 上传，可打开解压得到的仓库根目录，先在本地创建提交，再添加你自己的远程地址：

```bash
git init -b main
git add -A
git commit -m "Add paper review polishing skill"
git remote add origin https://github.com/YOUR-NAME/YOUR-REPO.git
git push -u origin main
```

在已有仓库中请沿用现有 Git 配置，不要重复初始化。发布前可自行选择是否添加许可证。这个模板未代你发布，也没有装入私人稿件、账号信息、访问令牌或机器路径。

## 可选检查

Skill 本身不需要安装任何包。附带 Python 3 标准库脚本，仅标出常见防御性话术，不执行改稿：

```bash
python .agents/skills/paper-review-polish/scripts/check_defensive.py manuscript.md
python -m unittest discover -s tests -v
```

检查结果要结合证据上下文。稿件应诚实呈现实验条件、相反结果、零效应和统计不确定性；脚本不是同行评审，也不负责判断研究设计。样例和公开文章比较均为独立参考，不提供任何论文的录用保证。
