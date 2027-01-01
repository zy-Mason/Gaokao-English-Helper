# GitHub 上 Gaokao（高考）相关仓库汇总

> **数据来源**：GitHub 官方 REST API（`api.github.com/search/repositories`），非第三方整理或模型记忆。  
> **检索时间**：2026-12-27  
> **检索关键词**：`gaokao`、`高考`、`志愿填报`、`高考志愿`、`高考真题`、`高考题库`、`录取分数`、`新高考`、`高考爬虫`、`gaokao 志愿/真题/题库/爬虫`、`college entrance exam`、`GaokaoCompass` 等，分页抓取后按仓库 ID 与名称去重。  
> **收录数量**：**3480** 个主题明确的高考相关仓库（原始命中去重 6984 个）。  
> **排除规则**：① 面向 AI/大模型的评测基准与榜单（如 GAOKAO-Bench、GAOKAO-Eval、GAOKAO-MM、AI-Gaokao、Llmeval-Gaokao2024-Math 等，共排除 53 个）；② 无描述且名称无高考指向的个人练习、仅在描述中顺带提及高考的泛命中（共排除 3504 个）。  
> **保留内容**：明确收录 AI 应用类项目（AI 出默写、组卷、智能辅导、Agent/Skill、RAG、面向应用的数据 API）与爬虫、题库、志愿填报、小程序等。  
> **说明**：简要说明基于 GitHub 官方 description 精简，高星项目附中文概括，英文描述保留官方原文；各类内按 Star 降序排列。

## 分类目录

- [1. 志愿填报 / 录取数据 / 推荐系统](#1-志愿填报--录取数据--推荐系统)（1031 个）
- [2. 真题试卷 / 题库 / 备考资料](#2-真题试卷--题库--备考资料)（445 个）
- [3. AI 应用 / Skill / Agent / 智能辅导](#3-ai-应用--skill--agent--智能辅导)（367 个）
- [4. 爬虫 / 数据采集 / 公开数据集](#4-爬虫--数据采集--公开数据集)（65 个）
- [5. 学习工具 / 小程序 / 应用系统](#5-学习工具--小程序--应用系统)（336 个）
- [6. 资讯 / 资源导航 / 社区](#6-资讯--资源导航--社区)（22 个）
- [7. 其他明确高考相关](#7-其他明确高考相关)（1214 个）

## 1. 志愿填报 / 录取数据 / 推荐系统

1. [alchaincyf/zhangxuefeng-skill](https://github.com/alchaincyf/zhangxuefeng-skill) · ★10951 · — — 张雪峰认知操作系统 Skill：面向高考志愿、考研与职业规划的实战思维框架
2. [DevnorsAI/devnors-data-python](https://github.com/DevnorsAI/devnors-data-python) · ★1071 · Python — 中国数据 API 的 Python SDK，包含高考志愿填报等数据查询
3. [DevnorsAI/devnors-data-mcp](https://github.com/DevnorsAI/devnors-data-mcp) · ★999 · Python — 面向 AI Agent 的中国数据 MCP Server，含高考志愿填报数据
4. [ziqihe10-droid/xuefeng-agent](https://github.com/ziqihe10-droid/xuefeng-agent) · ★907 · Python — AI 高考志愿顾问 — 会追问、会分析、敢说真话
5. [a18515373115-droid/ZhangXueFeng-skill](https://github.com/a18515373115-droid/ZhangXueFeng-skill) · ★325 · — — 看到有人用女娲skill捏了zhangxuefeng-skill，体验了下，只有张雪峰的情绪价值，缺少了对数据准确性的保障。于是萌生了迭代到一个数据更准确的版本，能够真正为参与高考的学子和望子成龙/凤的焦灼父母们提供准确决策依据的高考Agent。
6. [visionsss/recommend_system_version2](https://github.com/visionsss/recommend_system_version2) · ★187 · Python — 高考志愿推荐系统
7. [DiamonWoo/Laosheng.top](https://github.com/DiamonWoo/Laosheng.top) · ★152 · HTML — 老生常谈，节约您的搜寻时间。Laosheng.top 一带一路民间站，全球免费云媒体，五大洲的报纸、电视、通讯社；The Belt and Road Cloud Media。 外交国别速查表，央企股票全家福。高等院校三千所，国际组织四大类。 中国法律简目…
8. [fjx13038033078/ruoyi-CERS](https://github.com/fjx13038033078/ruoyi-CERS) · ★143 · Java — 基于SpringBoot的高考志愿填报推荐系统，融合两种传统推荐算法（协同过滤+基于内容），实现各省高校分布的地图热力图显示。
9. [electronic-pig/gkvr_system_backend](https://github.com/electronic-pig/gkvr_system_backend) · ★111 · Java — 高考志愿推荐系统后端（Java）
10. [SangYuhiter/Knowledge-Map-and-Question-Answer](https://github.com/SangYuhiter/Knowledge-Map-and-Question-Answer) · ★107 · HTML — 毕业设计--面向高考招生咨询的问答系统设计与实现
11. [electronic-pig/gkvr_system_frontend](https://github.com/electronic-pig/gkvr_system_frontend) · ★101 · Vue — 高考志愿推荐系统前端（Vue）
12. [JieChiang/VRS-Zhiyuan-Recommendation](https://github.com/JieChiang/VRS-Zhiyuan-Recommendation) · ★99 · Python — VRS志愿推荐系统：FastAPI + Neo4j + DeepSeek，浙江高考历史资料示例，含Excel数据模板。
13. [Pilot1799/Zhangxuefeng-AI-gaokao](https://github.com/Pilot1799/Zhangxuefeng-AI-gaokao) · ★96 · Batchfile — 本地知识库 + Qdrant 向量引擎 + 大模型的开源高考志愿咨询系统
14. [dongsheng123132/gaokao-mentor-wisdom](https://github.com/dongsheng123132/gaokao-mentor-wisdom) · ★68 · HTML — 张雪峰高考建议的结构化 JSON 知识库（105 条语录，含专业选择与就业前景）
15. [ZeoxCode/gaokao-advisor-skill](https://github.com/ZeoxCode/gaokao-advisor-skill) · ★66 · — — 面向考生与家长的高考志愿决策 Agent Skill
16. [qukequke/university-knowledge-map](https://github.com/qukequke/university-knowledge-map) · ★64 · Python — 基于国内大学构造的neo4j知识图谱，并进行简单问答，帮助了解大学，填报高考志愿
17. [mumigha/school_Statistics](https://github.com/mumigha/school_Statistics) · ★56 · Python — 高考志愿，统计大学爬虫
18. [wonbest/GaoKao](https://github.com/wonbest/GaoKao) · ★53 · TypeScript — 高考志愿填报推荐系统
19. [siu91/easy_university_selection](https://github.com/siu91/easy_university_selection) · ★51 · Python — 一个抓取全国高校历年在各地区的入取分数线的项目，用于高考学生筛选学校
20. [laofeijio2020ojbk2022/gaokaoweb](https://github.com/laofeijio2020ojbk2022/gaokaoweb) · ★48 · JavaScript — 高考志愿推荐网站，Python 爬虫 + Spark 数据处理 + Django
21. [Laz8Noy/kaoyan408-share](https://github.com/Laz8Noy/kaoyan408-share) · ★48 · HTML — 考研 408 公开资料库（全口径 22408/11408/自命题）：择校数据、三源考情核对、录取分数统计、408 交互学习工具；欢迎 AI agent 与考生按 README「数据征集」节规范投稿院校数据
22. [firmianay/gaokao](https://github.com/firmianay/gaokao) · ★46 · Python — 高考志愿参考系统
23. [yaodingw/ceeasPython](https://github.com/yaodingw/ceeasPython) · ★45 · Python — 高考志愿系统数据获取爬虫code
24. [azheea/score_to_school](https://github.com/azheea/score_to_school) · ★43 · Python — 使用掌上高考的接口 爬取高考往年录取分数
25. [Fatomys/gaokao](https://github.com/Fatomys/gaokao) · ★40 · Vue — 高考志愿推荐系统（数据来自掌上高考，Vue）
26. [666bears/Filling](https://github.com/666bears/Filling) · ★36 · — — 基于Java+SpringBoot+Vue的研究生志愿填报辅助系统(源代码+数据库+万字文档+ppt)角色：管理员、用户 当游客打开系统的网址后，首先看到的就是首页界面。在这里，游客能够看到研究生志愿填报辅助系统的导航条显示首页、院校信息、公告信息…
27. [666bears/VolunteerAssistance](https://github.com/666bears/VolunteerAssistance) · ★35 · — — 基于SSM的飞机订票系统(源代码+数据库+配套论文+ppt) java毕业设计，基于微信小程序，基于安卓毕业设计，机器学习，大数据毕业设计，Python+Django+Vue ，php ，Flask,node.js ，SpringBoot Vue，SSM…
28. [labolado/gaokao_2016-2020](https://github.com/labolado/gaokao_2016-2020) · ★34 · — — 2016–2020 年全国高考录取分数线数据汇总
29. [666bears/ExaminationVolunteer](https://github.com/666bears/ExaminationVolunteer) · ★33 · — — 基于SSM的飞机订票系统(源代码+数据库+配套论文+ppt) java毕业设计，基于微信小程序，基于安卓毕业设计，机器学习，大数据毕业设计，Python+Django+Vue ，php ，Flask,node.js ，SpringBoot Vue，SSM…
30. [choucisan/GaokaoCompass](https://github.com/choucisan/GaokaoCompass) · ★33 · — — 覆盖 31 省、2017–2025 的 1100 万条高考招生录取数据集
31. [cszmzh/voluntary-filling-system](https://github.com/cszmzh/voluntary-filling-system) · ★32 · Java — 这是一个大学生社团或组织的新生志愿填报管理系统，后台基于SpringBoot+MySQL。
32. [Fankekeke/volunteer_cos](https://github.com/Fankekeke/volunteer_cos) · ★32 · Vue — 基于Springboot与Vue的高考志愿填报系统、志愿辅助系统、智能志愿填报平台。包括不限于 公告管理、学校管理、专业管理、学校专业绑定、学校评价、学校专业分数线、志愿信息、志愿申请、消息管理、学生管理、数据统计，校信息修改、学校专业绑定、学校评价管理…
33. [bcefghj/zhang-xuefeng-memorial](https://github.com/bcefghj/zhang-xuefeng-memorial) · ★29 · — — 张雪峰老师纪念项目 —— 高考志愿AI顾问知识库 | 雪峰不灭，薪火相传 | Memorial project for Zhang Xuefeng (1984-2026), continuing his mission to bridge the…
34. [xiaozhima520mayi/SeatSystem](https://github.com/xiaozhima520mayi/SeatSystem) · ★29 · CSS — 随着高校招生规模的扩大以及学生对知识的渴求，图书馆尤其是高校图书馆的座位数量已经不能满足学生日常的需求，特别是临近考试期间，霸占座位、抢坐、更有甚者为此大打出手，此类问题经常发生。这不仅破坏了阅览室的良好阅读环境…
35. [li-fengjie/gaokao](https://github.com/li-fengjie/gaokao) · ★28 · — — 高考分析小程序（参赛项目），提供高校与专业信息查询
36. [phpcws/AI-Preference-Selection](https://github.com/phpcws/AI-Preference-Selection) · ★28 · — — 基于Django和智能算法的高考志愿填报推荐系统
37. [YSblack/Destiny](https://github.com/YSblack/Destiny) · ★28 · Python — 高考填报志愿平台，模拟测试
38. [449627440/EasyTop](https://github.com/449627440/EasyTop) · ★26 · Java — 随着国家深化考试招生改革，志愿填报的科学性显得愈发重要，各类志愿填报服务也蓬勃发展起来。然而由于信息不对称性，算法缺乏精确性等问题，行业典范仍未出现。作为一款基于人工神经网络进行高考分数预测并指导考生填报的资讯工具类安卓端移动应用，《易志通》应运而生…
39. [KakarottoCui/SpringBootVueGaoKao](https://github.com/KakarottoCui/SpringBootVueGaoKao) · ★26 · Java — 基于Java，SpringBoot和Vue高考志愿填报辅助系统设计
40. [vasthan/gaokao-crawler](https://github.com/vasthan/gaokao-crawler) · ★26 · Java — 爬取全国大学历年高考录取分数的 Java 小工具
41. [scottyzh/gaokao-recommend-system](https://github.com/scottyzh/gaokao-recommend-system) · ★25 · JavaScript — 高考志愿填报推荐系统
42. [ZedeX/zhangxuefeng-legency](https://github.com/ZedeX/zhangxuefeng-legency) · ★25 · JavaScript — 张雪峰高考及考研问答集
43. [eshoyuan/GaokaoRecommend](https://github.com/eshoyuan/GaokaoRecommend) · ★23 · Python — 基于 Django 的高考志愿推荐系统
44. [Jsoneft/gaokao-zhiyuan](https://github.com/Jsoneft/gaokao-zhiyuan) · ★22 · Go — 高考志愿填报辅助系统（Go）
45. [lyscf/gaokao-analytics](https://github.com/lyscf/gaokao-analytics) · ★21 · Python — 利用python爬虫爬取高考录取分数线，招生计划以及学校计划
46. [Zylcyl/gaokao-advisor](https://github.com/Zylcyl/gaokao-advisor) · ★21 · — — 高考志愿填报智能顾问 —— 基于多 Skill 协调架构的 AI 志愿填报系统
47. [bysj2022NB/gaokao_springboot_vuejs_nb666](https://github.com/bysj2022NB/gaokao_springboot_vuejs_nb666) · ★20 · Java — 计算机毕业设计之SpringBoot+Vue.js高考志愿填写分析推荐系统 高考志愿推荐系统 高考大数据分析 大数据毕业设计(大屏、推荐算法、支付技术)
48. [EvanYao826/china-university-admission](https://github.com/EvanYao826/china-university-admission) · ★20 · Python — 一站式查询全国高校历年高考、研究生招生分数线、录取人数及政策文件，支持离线使用，数据打包在 SQLite 中，无需联网。
49. [SatoriYoukai/2026_Zhejiang_gaokao_enrollment_database](https://github.com/SatoriYoukai/2026_Zhejiang_gaokao_enrollment_database) · ★19 · Python — 2026浙江高考录取数据清洗
50. [Juuuusper/College-entrance-examination-volunteer-auxiliary-filling-system](https://github.com/Juuuusper/College-entrance-examination-volunteer-auxiliary-filling-system) · ★18 · Java — (APP version)高考志愿辅助填报系统 用户：高考考生（山东、江西、安徽三省，有待补充） 背景：为了更好地服务考生的志愿填报，为考生个性化推荐学校与专业，帮助其快速获得所需要的高校信息，为考生提供报考决策参考，开发此系统
51. [greathaoliu/gaokao-zhiyuan-skill](https://github.com/greathaoliu/gaokao-zhiyuan-skill) · ★17 · — — Codex skill for guided 2026 Gaokao college application planning
52. [jinzcdev/college-entrance-examination-spider](https://github.com/jinzcdev/college-entrance-examination-spider) · ★16 · Python — 浙江高考录取分数线爬虫
53. [bysj2022NB/gaokao_python_spark_flink_lstm_rec2023_nb666](https://github.com/bysj2022NB/gaokao_python_spark_flink_lstm_rec2023_nb666) · ★15 · Python — 计算机毕业设计Python+Spark+Flink高考志愿推荐系统 高考大数据分析 高考爬虫可视化系统 大数据毕业设计 高考系统 高考志愿填写推荐系统
54. [cyxsf/gaokao](https://github.com/cyxsf/gaokao) · ★15 · Vue — 高考志愿填报系统
55. [froginwe11/college_recommend_system_share](https://github.com/froginwe11/college_recommend_system_share) · ★14 · — — 033 基于Spark的高考报名信息推荐系统-设计展示 python pyspark hadoop django scrapy vue element-plus 协同过滤算法 通过scrapy爬虫框架抓取“阳光高考”网站上的大学数据(包括了学校名称…
56. [HA7CH/gaokao-pro](https://github.com/HA7CH/gaokao-pro) · ★14 · TypeScript — 中国高考志愿规划 CLI · 用 Claude Code / Codex / Cursor 查招生数据、出冲稳保推荐 · gaokao.ha7ch.com
57. [Rafael-Luo/spider-college](https://github.com/Rafael-Luo/spider-college) · ★14 · Python — :bug:爬取全国高校的基本信息以及高考录取分数线
58. [ruibinmin/XFeng](https://github.com/ruibinmin/XFeng) · ★14 · JavaScript — 张小峰：一站式AI高考志愿填报助手
59. [amenzai/voluntary-reporting](https://github.com/amenzai/voluntary-reporting) · ★12 · — — 一本关于高考志愿填报的书
60. [WhereIsHeroFrom/zhiyuan](https://github.com/WhereIsHeroFrom/zhiyuan) · ★12 · HTML — 志愿填报原型
61. [XucroYuri/lever-gaokao](https://github.com/XucroYuri/lever-gaokao) · ★12 · Python — Lever-GaoKao: 基于人生杠杆理念的高考志愿填报智能体
62. [Jonelsy/Vue_volunteer](https://github.com/Jonelsy/Vue_volunteer) · ★11 · Vue — 内蒙古高考志愿填报系统，本系统为计算机毕业设计，前台使用VUE3+Pinia+Router+axios+Element ui为主要技术，涉及一些校正验证引用组件，后端使用node.js配置nest.js框架开发，数据库为mysql8。本项目在开发中…
63. [mrzxc/gaokao](https://github.com/mrzxc/gaokao) · ★11 · PHP — 模拟高考志愿填报系统
64. [05TCLJH/zhangxuefeng-agent](https://github.com/05TCLJH/zhangxuefeng-agent) · ★10 · Python — 张雪峰升学规划智能体 - 基于大语言模型的高考志愿填报助手
65. [HoukChen/gaokao-admission-data](https://github.com/HoukChen/gaokao-admission-data) · ★10 · — — 中国高考录取数据：覆盖30省院校录取、专业录取、招生计划、一分一段、批次线及院校专业信息，提供结构清晰的 Excel 数据。
66. [landuochong/zhangxuefeng-skill](https://github.com/landuochong/zhangxuefeng-skill) · ★10 · — — 张雪峰.skill — 张雪峰的认知操作系统。高考志愿/考研/职业规划的实战思维框架。由女娲.skill生成。
67. [charlieJ107/gaokao](https://github.com/charlieJ107/gaokao) · ★9 · CSS — 免费开源的高考志愿查询系统
68. [fendaq/EducationKnowledgeGraph](https://github.com/fendaq/EducationKnowledgeGraph) · ★9 · — — EducationKnowledgeGraph, focused on education and exam knowledge which can enable the computation and application based on…
69. [fython/GDGaoKaoQuery-Android](https://github.com/fython/GDGaoKaoQuery-Android) · ★9 · Kotlin — 广东高考录取结果查询 Android 端 (Kotlin)
70. [sgblizzard/gaokao-advisor](https://github.com/sgblizzard/gaokao-advisor) · ★9 · Python — 本地运行的高考志愿推荐程序
71. [TsangHaotian/GaokaoHelper](https://github.com/TsangHaotian/GaokaoHelper) · ★9 · JavaScript — 基于 AI 大语言模型的多角色对话工具，专注高考志愿填报辅助。支持单聊和群聊模式，可同时召唤多个 AI 角色围绕同一话题展开讨论。
72. [cszmzh/report-application-front-end](https://github.com/cszmzh/report-application-front-end) · ★8 · HTML — 本项目为2020实战学生志愿填报信息管理系统的前端部分源码，基于html+js+jquery+bootstrap
73. [FunkLiu/A-mini-porgram-about-Gaokao](https://github.com/FunkLiu/A-mini-porgram-about-Gaokao) · ★8 · JavaScript — 关于高考信息收集和志愿推荐的微信小程序
74. [LuoDaa/CN-Grad-Consult-Dataset](https://github.com/LuoDaa/CN-Grad-Consult-Dataset) · ★8 · — — 本数据集是面向考研与高校招生教育领域的垂直语料库，包含知识性文本（CPT）与问答式指令微调数据（SFT）。内容覆盖招生目录、政策解读、院校概况、历年分数线、考试结构解析与考生备考经验等。 总文件大小：约 398.36 MB 数据来源：研招网…
75. [phamnazage-jpg/gaokao-volunteer-system](https://github.com/phamnazage-jpg/gaokao-volunteer-system) · ★8 · Python — 高考志愿填报智能系统 v2.0 - 27省支持+自动规范检查+可视化报告
76. [piyingw/ai-gaokao](https://github.com/piyingw/ai-gaokao) · ★8 · Java — AI高考志愿系统
77. [Business-Unit-for-Gaokao/yangguanggaokao](https://github.com/Business-Unit-for-Gaokao/yangguanggaokao) · ★7 · HTML — 阳光高考专业信息爬虫 - 爬取高校专业目录、详细介绍、开设院校等数据
78. [justDance-everybody/gaokao-advisor-mvp](https://github.com/justDance-everybody/gaokao-advisor-mvp) · ★7 · JavaScript — 高考志愿AI决策顾问 (MVP版) - 产品、技术与测试文档库
79. [TKbai/exam20200222v1](https://github.com/TKbai/exam20200222v1) · ★7 · PHP — 山东省高考志愿辅助决策系统
80. [1mperius/examination](https://github.com/1mperius/examination) · ★6 · Java — 高考志愿填报辅助系统
81. [bysj2022NB/gaokao_spark_hive_hadoop2024](https://github.com/bysj2022NB/gaokao_spark_hive_hadoop2024) · ★6 · Java — 计算机毕业设计屌爆了hadoop+spark+hive高考数据分析可视化大屏 高考爬虫 高考志愿填报推荐推荐系统 高考分数线预测 数据仓库 大数据毕业设计 大数据毕业设计 知识图谱 大数据毕业设计 预测系统 实时计算 离线计算 数据仓库 人工智能 神经网络
82. [JackieZheng/gaokao-2027-notes](https://github.com/JackieZheng/gaokao-2027-notes) · ★6 · HTML — 《2027高考志愿填报指北》网页版 —— 高报笔记全编，单页 HTML 在线阅读
83. [kielsun/highschool_infos](https://github.com/kielsun/highschool_infos) · ★6 · Python — 高考志愿爬虫
84. [meet404/College-Entrance-Examination-Application-System](https://github.com/meet404/College-Entrance-Examination-Application-System) · ★6 · HTML — 高考志愿填报智能辅助系统的设计与实现
85. [TimVerion/college_preference](https://github.com/TimVerion/college_preference) · ★6 · Java — 高考志愿javaweb代码
86. [toString122/entry-score](https://github.com/toString122/entry-score) · ★6 · Python — 爬取近几年大学各专业录取分数线
87. [TsangHaotian/python_40_Parallel_College_Volunteering_for_College_Entrance_Examination](https://github.com/TsangHaotian/python_40_Parallel_College_Volunteering_for_College_Entrance_Examination) · ★6 · Python — 3+2+1地区40个平行志愿高考报考模拟系统(基于福建高考)
88. [vicalloy/gaokao](https://github.com/vicalloy/gaokao) · ★6 · HTML — 历年高考人数及录取率 1977~2023
89. [wangzhe0417/gaokao](https://github.com/wangzhe0417/gaokao) · ★6 · CSS — 简单的高考志愿填报助手
90. [wuxidixi053-a11y/gaokao-volunteer-skill](https://github.com/wuxidixi053-a11y/gaokao-volunteer-skill) · ★6 · Python — 一个面向中国高考志愿填报场景的院校与专业尽调 Skill，重点关注官方数据核验、录取位次、招生计划、毕业去向和隐藏风险。
91. [yanshen2953/gaokao-application-report-skill](https://github.com/yanshen2953/gaokao-application-report-skill) · ★6 · PowerShell — 高考志愿填报 Codex skill：位次定位、冲稳保、就业升学、校园生活与图表报告
92. [zhangzhe197/College-Entrance-Examination-Volunteer-Filling-Auxiliary-System](https://github.com/zhangzhe197/College-Entrance-Examination-Volunteer-Filling-Auxiliary-System) · ★6 · HTML — 高考志愿填报辅助系统
93. [zisu-dev/zj-gaokao](https://github.com/zisu-dev/zj-gaokao) · ★6 · TypeScript — 浙江高考志愿填报助手
94. [zouclang/gaokao-expert-skill](https://github.com/zouclang/gaokao-expert-skill) · ★6 · — — 适用于院校+专业组的新高考志愿填报输出40个专业组
95. [zyd915/xz](https://github.com/zyd915/xz) · ★6 · JavaScript — 高考志愿填报系统
96. [2327937233/zhangxuefeng-gaokao-registration-website](https://github.com/2327937233/zhangxuefeng-gaokao-registration-website) · ★5 · Python — 本项目是使用zhangxuefeng-skill实现的高考志愿填报，实现志愿咨询、冲稳保推荐、专业就业分析和10年后压力测试、项目同步方案、高校目录名单以及就业前景分析等功能。将教育选择、家庭风险、专业壁垒…
97. [ABaiMate/GaoKao_Recommend](https://github.com/ABaiMate/GaoKao_Recommend) · ★5 · JavaScript — 基于协同过滤算法的高考志愿推荐系统
98. [ariescc/BigData-GKgrade](https://github.com/ariescc/BigData-GKgrade) · ★5 · Python — 大数据分析 高考报志愿辅助
99. [bbhzyq-dotcom/hngaokazhiyuan](https://github.com/bbhzyq-dotcom/hngaokazhiyuan) · ★5 · Python — 河南考生高考志愿填报系统
100. [fypklanfanqie/ntu-from-lanfanqie-zhaosheng](https://github.com/fypklanfanqie/ntu-from-lanfanqie-zhaosheng) · ★5 · JavaScript — # 南通大学本科招生网 🎓 一个由南通大学学生自主打造的招生宣传网站，采用 Apple 设计风格 + 液态玻璃效果，为高考考生提供沉浸式校园浏览体验。
101. [jfzy-lab/GCRC](https://github.com/jfzy-lab/GCRC) · ★5 · — — This work focuses on multiple-choice questions in Gaokao Chinese. A highly challenging multiple-choice MRC task is from the…
102. [jlumxlqg-dot/gaokao-zhiyuan](https://github.com/jlumxlqg-dot/gaokao-zhiyuan) · ★5 · HTML — 免费开源的高考志愿系统：位次法冲稳保 + 敢说真话的 AI 解读，全程公开制作
103. [lzlzlz666/2024-Postgraduate-information](https://github.com/lzlzlz666/2024-Postgraduate-information) · ★5 · — — 2024计算机专业相关，考研信息录取分数线（含初试、复试分）汇总，含各个省份和学校
104. [maliangone/zhangxuefeng-skill-ultimate-version](https://github.com/maliangone/zhangxuefeng-skill-ultimate-version) · ★5 · — — 张雪峰.skill v2 · 含2025就业蓝皮书数据 + 全国分数线 · 高考志愿填报 AI 顾问
105. [myysophia/educhoice-ai](https://github.com/myysophia/educhoice-ai) · ★5 · Python — 这个系统的主要目标是帮助考生和家长更好地了解高校信息，分析历年数据，做出更明智的志愿填报决策。通过 AI 技术，让复杂的院校选择过程变得更简单、更智能
106. [rainyautumn520/xuefeng-agent](https://github.com/rainyautumn520/xuefeng-agent) · ★5 · Python — 雪峰Agent — AI高考志愿顾问，移动端适配版
107. [shenwang2/gaokao-zhiyuan-advisor](https://github.com/shenwang2/gaokao-zhiyuan-advisor) · ★5 · PowerShell — 一个辅助你进行高考志愿填报的skill，自动获取当地官方数据，根据你的分数以及其他详细信息，然后给出合理化志愿建议
108. [xingruiqiang/gaokao-advisor](https://github.com/xingruiqiang/gaokao-advisor) · ★5 · Java — 高考志愿填报AI助手
109. [ZhangYuanJie-SJTU/zhangxuefeng-quiz](https://github.com/ZhangYuanJie-SJTU/zhangxuefeng-quiz) · ★5 · Python — 张雪峰智能志愿百科 - AI驱动的高考志愿/考研/就业分析平台
110. [2327937233/gaokao-spider](https://github.com/2327937233/gaokao-spider) · ★4 · Python — 面向高校官网录取分数线的python爬虫
111. [chaochaoji/gaokao-advisor](https://github.com/chaochaoji/gaokao-advisor) · ★4 · Python — 张雪峰风格的高考志愿AI助手
112. [coder-liyang/tianzhiyuan](https://github.com/coder-liyang/tianzhiyuan) · ★4 · PHP — 简单的分析高考分数应该投档的学校级别
113. [freshleaf/gktb101](https://github.com/freshleaf/gktb101) · ★4 · Handlebars — 高考填报，数据分析网站
114. [genana/college_wish](https://github.com/genana/college_wish) · ★4 · — — 高考录取数据查询系统
115. [itcoderyhl/ncee-server](https://github.com/itcoderyhl/ncee-server) · ★4 · HTML — 基于springboot+vue前后端分离的高考志愿填报系统（源码+万字论文），系统包含管理员、学校用、学生角色，功能如下： 管理员：首页（录取人数图表统计；报考人数柱状图统计）；用户管理；学校管理；志愿信息；留言管理回复；公告信息；个人信息；密码修改…
116. [JackieZheng/gaokao-2027-guide](https://github.com/JackieZheng/gaokao-2027-guide) · ★4 · HTML — 2027 高考志愿填报指南 · 在线网页版（HTML 单页，图片全部 base64 内嵌）
117. [lsy7800/HighSchoolMatch](https://github.com/lsy7800/HighSchoolMatch) · ★4 · Python — 一个中考志愿填报辅助项目
118. [LvZiJun/qtsy-claw-skill](https://github.com/LvZiJun/qtsy-claw-skill) · ★4 · Python — 蜻蜓生涯高考志愿填报智能助手，使用蜻蜓生涯官网数据库，高考志愿填报行业专业数据查询SKILL。
119. [Magicdover/China-Universities-2026](https://github.com/Magicdover/China-Universities-2026) · ★4 · JavaScript — 中国高校全景 2026 · 188 所院校的分布地图、多维分类、志愿填报「冲稳保」与校徽（纯静态，离线可用）
120. [mengbo/ln-admission-db](https://github.com/mengbo/ln-admission-db) · ★4 · Python — 辽宁省高考招生信息数据库
121. [myysophia/EduChoice](https://github.com/myysophia/EduChoice) · ★4 · Go — 高考志愿填报系统
122. [Neo-bot1998/gaokao-advisor-henan](https://github.com/Neo-bot1998/gaokao-advisor-henan) · ★4 · Python — 高考志愿填报智能推荐 - 106万条真实录取数据 - 跨省份冲稳保
123. [sbnuc/volunteer-henan](https://github.com/sbnuc/volunteer-henan) · ★4 · JavaScript — 本系统面向河南高考生，整合全国高校近三年完整录取分数线、位次数据库，融合 MBTI、霍兰德、大五人格、DISC、九型五类性格测评构建双维度智能推荐模型。系统标准化存储各省投档线、一分一段、院校专业标签，通过位次波动测算录取概率…
124. [secnotes/gaokao](https://github.com/secnotes/gaokao) · ★4 · HTML — 新高考普通批投档线（录取最低分数线），数据来源于各省份官方渠道，经过数据收集、清洗，整合而成。
125. [ShallowRecall/Python-DataAnalysis](https://github.com/ShallowRecall/Python-DataAnalysis) · ★4 · Python — 基于Python的全国高考录取分数以及大学分布的数据分析
126. [SingleRMB/GKRecommend](https://github.com/SingleRMB/GKRecommend) · ★4 · — — 基于协同过滤、灰色预测、CRITIC权重算法的高考推荐系统
127. [Tomzkl/college-admission-guide](https://github.com/Tomzkl/college-admission-guide) · ★4 · — — 中国高中生升学全路径开源指南 | 30+条路径 · 从高考到海外 · 缩小信息差 | AI-Ready Claude Code Skill
128. [tvvshow/gokao](https://github.com/tvvshow/gokao) · ★4 · Go — 高考志愿填报系统是一个多服务架构项目，提供志愿推荐、数据查询、用户与支付能力。后端基于 Go 微服务，前端基于 Vue 3，推荐能力包含 C++ 模块并通过 CGO 集成。
129. [yancy61/-RAG-](https://github.com/yancy61/-RAG-) · ★4 · Python — 基于 Streamlit、LangChain 和 ChromaDB 的贵州省高考志愿智能推荐系统
130. [yutingyan/gktb](https://github.com/yutingyan/gktb) · ★4 · JavaScript — 高考填报系统（微信小程序）
131. [zhaopeng309/Lucid](https://github.com/zhaopeng309/Lucid) · ★4 · Python — 高考志愿填报
132. [zhpd/awesome-gaokao](https://github.com/zhpd/awesome-gaokao) · ★4 · — — 高考报考的国内院校总览
133. [3033193864-shecheng/-scd-](https://github.com/3033193864-shecheng/-scd-) · ★3 · Python — 这个系统是一个高考志愿填报辅助工具，主要有以下功能： 数据采集 — 自动从阳光高考网、软科排名网、教育部学科评估三个来源爬取高校信息、历年录取分数线、大学排名和学科评估数据。 数据清洗 — 对采集到的原始数据自动去重、异常值检测、缺失值填充…
134. [37-7/gugujiaoshou-physics-qa](https://github.com/37-7/gugujiaoshou-physics-qa) · ★3 · HTML — 物理系咕咕叫兽「好题分享」评论区物理题集：255 个高考物理问题，含 LaTeX 公式与图片，支持收藏/已阅
135. [666keke/Shanghai-Gaokao](https://github.com/666keke/Shanghai-Gaokao) · ★3 · TypeScript — 上海高考 2020-2025 年普通批次投档数据，辅助志愿填报。/ Shanghai Gaokao 2020-2025 admission data to assist with university applications.
136. [Axton-Tang/Volunteer-Analysis](https://github.com/Axton-Tang/Volunteer-Analysis) · ★3 · Vue — 2020中南林业科技大学志愿填报分析系统
137. [bankang18/flask-gaokao](https://github.com/bankang18/flask-gaokao) · ★3 · JavaScript — 高考志愿推荐系统
138. [bysj2022NB/python_django_pyspark_gaokao_rec2025](https://github.com/bysj2022NB/python_django_pyspark_gaokao_rec2025) · ★3 · Python — 计算机毕业设计碾压导师Python+Django高考志愿填报推荐系统 高考分数线预测 高考预测 高考大数据分析 Hadoop PySpark 机器学习 深度学习 Python Scrapy分布式爬虫 机器学习 大数据毕业设计 数据仓库 大数据毕业设计…
139. [caicaivic0322/AI-](https://github.com/caicaivic0322/AI-) · ★3 · JavaScript — ai帮你填报高考志愿
140. [cmdpe/Gaokao](https://github.com/cmdpe/Gaokao) · ★3 · Python — 山东省高考通过投档表和自己的排名得到录取结果
141. [Condorcyh/Nemtr](https://github.com/Condorcyh/Nemtr) · ★3 · Java — 毕设项目：高考志愿填报推荐
142. [cyxsf/gaokao-back](https://github.com/cyxsf/gaokao-back) · ★3 · JavaScript — 高考志愿推荐咨询系统后台管理系统
143. [gaoloveAI/zhang-xuefeng-college-guidance](https://github.com/gaoloveAI/zhang-xuefeng-college-guidance) · ★3 · — — 用张雪峰的思想指导高考志愿填报
144. [HongLanx/IntelliZhiyuan](https://github.com/HongLanx/IntelliZhiyuan) · ★3 · Kotlin — 一款基于 Android 平台的高考志愿填报辅助工具。An Android application designed to assist Chinese Gaokao candidates in selecting universities.
145. [liudididi/BaiDuRen](https://github.com/liudididi/BaiDuRen) · ★3 · Java — 志愿填报
146. [liuhedev/liuhedev-skills](https://github.com/liuhedev/liuhedev-skills) · ★3 · Python — Agent Skills 集合：高考志愿填报顾问、网页版批量生图等
147. [meno-sh/meno-gaokao-counsellor](https://github.com/meno-sh/meno-gaokao-counsellor) · ★3 · Python — 高考志愿 reflective-equilibrium counsellor — standalone engine extracted from reflection-game
148. [QyqByte/GaoKaoForecast](https://github.com/QyqByte/GaoKaoForecast) · ★3 · JavaScript — 2021年河南省内高校和专业志愿填报推荐系统，主要查询结果指标为高考排名，次要指标为高考分数
149. [remember-chen-dy/major-agent](https://github.com/remember-chen-dy/major-agent) · ★3 · Vue — major-agent是一个基于 AI 的专业推荐系统，通过 8 个简单问题分析学生的兴趣、性格、能力和价值观，生成个性化的专业推荐报告。 不同于市面上基于分数和录取概率的志愿填报工具，Major Navigator…
150. [ScholarChen20/consultant](https://github.com/ScholarChen20/consultant) · ★3 · HTML — consultant高考志愿咨询智能体，基于LangChain4j从入门到实战项目全套项目，涵盖LangChain4j+ollama+RAG，Java传统项目AI智能化升级
151. [Sequin-hdd/COINFO](https://github.com/Sequin-hdd/COINFO) · ★3 · Jupyter Notebook — 高校窗（基于知识图谱的可视化高考志愿填报信息平台）
152. [setonlin007/gaokao-zhiyuan-skill](https://github.com/setonlin007/gaokao-zhiyuan-skill) · ★3 · Python — 高考志愿·诚实版 AI 助手（Claude Code skill）：硬数据确定性查表绝不经LLM、点级可回溯、不预测不承诺录取概率。广东首发(物理+历史)。
153. [shgzb99/CollegeEntranceSpider](https://github.com/shgzb99/CollegeEntranceSpider) · ★3 · HTML — 内蒙招生考试信息网的爬虫，爬取了往年高考报考志愿信息。数据可供查询提供报考建议
154. [stdinfo/CHSI_crawler](https://github.com/stdinfo/CHSI_crawler) · ★3 · Python — 爬取学信网（阳光高考）上的招生报名数据
155. [wei011/gaokao-zhiyuan-simulator](https://github.com/wei011/gaokao-zhiyuan-simulator) · ★3 · Python — 🎓 高考志愿录取概率模拟器：用34万条真实录取位次+平行志愿蒙特卡洛，为你的志愿表跑两万次模拟，算出滑档概率。零依赖，自带Web界面。
156. [xiaocai-119/gaokao](https://github.com/xiaocai-119/gaokao) · ★3 · JavaScript — 高考志愿查询
157. [xiapuyang/gaokao-adi](https://github.com/xiapuyang/gaokao-adi) · ★3 · Python — 高考志愿专业路径双功能 Skill：按分数推荐专业 + ADI 综合测评。Chinese Gaokao college major recommender & ADI path assessment skill for AI agents.
158. [yueheng-li/xixi-liaoning-skill](https://github.com/yueheng-li/xixi-liaoning-skill) · ★3 · — — 辽宁省高考志愿推荐引擎 · Claude Code Skill。Pipeline 多Agent架构 × 张雪峰视角 × T1-T4数据分级 × 六维度拆解 × 小众冷门赛道 × 定向委培汇总。不讲情怀看数据，不追热点看四年后饭碗在哪。
159. [ZaneLing/GaoKao](https://github.com/ZaneLing/GaoKao) · ★3 · Python — 安徽高考志愿填报系统
160. [ZE3kr/bjeea-bulk-query](https://github.com/ZE3kr/bjeea-bulk-query) · ★3 · Go — 北京高考录取结果批量查询工具
161. [ZhongQuinnKing/shiji](https://github.com/ZhongQuinnKing/shiji) · ★3 · HTML — 拾级 · 从高三到工位的军师——装进 Claude、豆包等 AI 助手的成长顾问：高考志愿到职场立足，十二条线 151 篇，随问随答、全免费。八套免费简历模板 ——「拾级聚足，连步以上。」（《礼记·曲礼》） | A mentor skill for AI…
162. [ZMcc18/gaokao-volunteer-advisor](https://github.com/ZMcc18/gaokao-volunteer-advisor) · ★3 · — — 本项目不是传统“分数→学校”的推荐器，而是面向高考生本人的场景化志愿决策 Skill。它通过专业故事库、成长轨迹、专业标签和 Socratic 访谈，帮助学生判断自己是否真正适合某类专业，再结合位次和录取数据形成志愿方案…
163. [zstar1003/zmex](https://github.com/zstar1003/zmex) · ★3 · HTML — 择木而栖：高考志愿院校地图与专业位次参考
164. [zyowo/zytb](https://github.com/zyowo/zytb) · ★3 · JavaScript — 寒假软件设计大赛，志愿填报小程序
165. [01Petard/consultant](https://github.com/01Petard/consultant) · ★2 · Java — 基于LangChain4j的RAG知识库AI志愿填报顾问系统
166. [2001-zewei/AI-gaokao](https://github.com/2001-zewei/AI-gaokao) · ★2 · Java — 高考志愿填报AI顾问平台
167. [Aether-liusiqi/compass](https://github.com/Aether-liusiqi/compass) · ★2 · Python — Compass - AI 高考志愿填报助手。内置五步法、冲稳保梯度策略、三大导向决策、各省投档规则速查。
168. [AimerYi/ZhiYuanTong](https://github.com/AimerYi/ZhiYuanTong) · ★2 · Java — 高考志愿推荐
169. [Arashi19901001/school_score](https://github.com/Arashi19901001/school_score) · ★2 · Python — 高考志愿分数查询
170. [Asteriya-PhD/majorexplorer](https://github.com/Asteriya-PhD/majorexplorer) · ★2 · HTML — 看清专业,再谈志愿 · Major Explorer — 湖北高考专业深度分析 + 智能推荐 + 公益项目
171. [bigwhites/Spring_mybaits_CS_system](https://github.com/bigwhites/Spring_mybaits_CS_system) · ★2 · Java — WTU计科Java大作业--基于springboot和mybaits的高考志愿填报系统
172. [Blueschen-vip/english-tutor](https://github.com/Blueschen-vip/english-tutor) · ★2 · — — 1V1英语老师（英语一对一老师）技能。当用户要学英语、练口语、纠正语法/写作、备考英语考试（剑桥少儿/KET/PET/中高考/四六级/考研/雅思/托福）、或为孩子寻求英语启蒙辅导时使用。覆盖 3 岁幼儿到成人全年龄段…
173. [bysj2022NB/pyspark_springcloud_gaokao_rec2024](https://github.com/bysj2022NB/pyspark_springcloud_gaokao_rec2024) · ★2 · Python — 计算机毕业设计SpringCloud+大模型微服务高考志愿填报推荐系统 高考大数据 SparkML机器学习 深度学习 人工智能 Python爬虫 知识图谱
174. [Caser-86/gaokao-tianzhiyuan.agent](https://github.com/Caser-86/gaokao-tianzhiyuan.agent) · ★2 · TypeScript — 高考志愿 LLM 应用工程项目：结构化证据、Skill 路由、规则降级、离线评测与本机演示；非生产填报服务
175. [Charlie-xl-max/AI_agent_LLM_RAG_about-school](https://github.com/Charlie-xl-max/AI_agent_LLM_RAG_about-school) · ★2 · Vue — 本项目设计并实现了一个基于Agentic RAG架构的协和学院招生咨询智能体，旨在通过知识图谱（Neo4j）与非结构化文档检索（RAG）的深度融合，有效解决传统大模型在处理招生分数、学费等精确数据时产生的“幻觉”与逻辑断裂问题。系统采用Vue3…
176. [chenmisss/gaokao-advisor-skill](https://github.com/chenmisss/gaokao-advisor-skill) · ★2 · — — 高考志愿填报顾问 Agent Skill：联网核验官方数据、防幻觉、冲稳保垫决策支持，支持 ZCode / Codex / Claude Code
177. [Chenwenwen1007/China-query-of-college-admission-score](https://github.com/Chenwenwen1007/China-query-of-college-admission-score) · ★2 · Python — 高考志愿填报辅助系统 | 基于官方投档数据的多省份录取分数线查询工具，支持湖南 / 广东 / 江西，选科过滤、冲稳保分层、SQLite 轻量部署 College admission score query system for China Gaokao.…
178. [CugLu/EnterTest](https://github.com/CugLu/EnterTest) · ★2 · Java — 高考志愿填报辅助系统
179. [danlimi/gaokao-college-application-preference-submission](https://github.com/danlimi/gaokao-college-application-preference-submission) · ★2 · Python — 高考志愿可视化填报工具
180. [daybreakcold/gaokao-agent](https://github.com/daybreakcold/gaokao-agent) · ★2 · Python — 高考智能志愿填报 agent
181. [destinyviolet/REC2020](https://github.com/destinyviolet/REC2020) · ★2 · JavaScript — 基于python的高考志愿填报系统
182. [digilentLZM/ToColleage](https://github.com/digilentLZM/ToColleage) · ★2 · JavaScript — 高考志愿辅助填报
183. [dsAI-Q/sdgkbk](https://github.com/dsAI-Q/sdgkbk) · ★2 · TypeScript — 帮忙山东考生填报高考志愿
184. [ErvinChen01/know-your-college](https://github.com/ErvinChen01/know-your-college) · ★2 · Python — Know Your College / 知校.Skill 是一个可验证事实驱动的志愿填报高校分析Skill
185. [FangHongDa/admissionsystem](https://github.com/FangHongDa/admissionsystem) · ★2 · — — 基于ssm的高考平行志愿填报系统，功能包括：系统管理，招生计划，学生管理，录取结果，自动分配，调剂管理，前端采用html+bootstrap，主要分两端Web端与管理后端，代码规范整洁，技术选型也非常经典，合适初学java编程者学习以及计算机专业学生。
186. [fypklanfanqie/-](https://github.com/fypklanfanqie/-) · ★2 · JavaScript — lanfanqie志愿网 - 高考志愿查询小程序 一款基于微信小程序云开发的高考志愿查询工具，为考生提供2023-2025年全国院校专业录取数据的智能检索服务。 核心功能 • 智能推荐：根据分数、位次智能匹配适合的院校和专业 • 多条件查询：支持按省份…
187. [gbwxy/gaokao-zhiyuan.skill](https://github.com/gbwxy/gaokao-zhiyuan.skill) · ★2 · Python — 指导高考志愿填报
188. [GeminiGuy/zhejiang-gaokao-admissions-service](https://github.com/GeminiGuy/zhejiang-gaokao-admissions-service) · ★2 · Python — 免费开源的浙江高考志愿填报参考服务，基于公开数据、位次分析和可解释规则，帮助普通家庭降低信息差。
189. [hswzhigao/gaokao-volunteer-advisor](https://github.com/hswzhigao/gaokao-volunteer-advisor) · ★2 · Python — 高考填报志愿指导skills
190. [isheng-eqi/gaokao-helper](https://github.com/isheng-eqi/gaokao-helper) · ★2 · — — 🎓 高考志愿填报智能助手 Claude Code Skill — 输入分数/位次/省份，自动搜索历年数据，冲稳保垫四层策略推荐院校专业，生成交互式HTML报告
191. [jcq15/chooseCourseHelper](https://github.com/jcq15/chooseCourseHelper) · ★2 · Python — 选课助手，获取开课列表及志愿填报信息，通过简单的操作即可进行选课系统没有的高级筛选功能。也可以设计算法自动帮你安排课程。
192. [jiedo/university_score_cn](https://github.com/jiedo/university_score_cn) · ★2 · Python — 分析中国大学录取分数线
193. [lanyuechuan/VoluntaryFillingSystem](https://github.com/lanyuechuan/VoluntaryFillingSystem) · ★2 · Python — 大学志愿填报系统
194. [lghui12138/gaokao-zhiyuan](https://github.com/lghui12138/gaokao-zhiyuan) · ★2 · JavaScript — 全国高考志愿填报与专业院校推荐工具，按省加载官方证据数据
195. [LHing567/gaokao-zhiyuan](https://github.com/LHing567/gaokao-zhiyuan) · ★2 · Python — 基于往年数据，适合山东新高考的专业志愿查询和一键排序的高效填报工具，可调整以适应其他省份。
196. [lpzhawei/gaokao-volunteer](https://github.com/lpzhawei/gaokao-volunteer) · ★2 · Python — 河北省高考志愿填报系统 - 基于2023-2025年投档数据的智能推荐工具
197. [maoxian1527-ops/step750](https://github.com/maoxian1527-ops/step750) · ★2 · JavaScript — 查院校分数线 · 记录每次考试成绩 · AI 复盘进退步 —— 高中生做的演示站，分数由算法生成
198. [Marchhhh/Col_entr](https://github.com/Marchhhh/Col_entr) · ★2 · C++ — 高考模拟录取系统（大一）
199. [mengxnn/gaokaozhiyuantianbao](https://github.com/mengxnn/gaokaozhiyuantianbao) · ★2 · JavaScript — 基于Django的高考志愿填报系统
200. [Monologuter/gkzy-platform](https://github.com/Monologuter/gkzy-platform) · ★2 · Java — 高考志愿填报平台
201. [Neo-bot1998/gaokao-advisor](https://github.com/Neo-bot1998/gaokao-advisor) · ★2 · Python — 🎓 高考志愿填报推荐系统 - 基于 gaokao.cn 实时数据
202. [NLeRWantFly/Inner-Mongolia-Volunteer-Application.skill](https://github.com/NLeRWantFly/Inner-Mongolia-Volunteer-Application.skill) · ★2 · Python — 提供一个可用的内蒙古志愿填报skill，主要目的是能够准确的获取分数线的信息，以及了解填报流程的情况下，帮助考生推荐志愿组，优先干净的支援组
203. [October-mao/ZhiYuan](https://github.com/October-mao/ZhiYuan) · ★2 · Java — 志愿填报系统
204. [pluot7/ai-volunteer-consultant](https://github.com/pluot7/ai-volunteer-consultant) · ★2 · HTML — 基于 Spring Boot + LangChain4j + Ollama 的本地化高考志愿填报 AI 问答系统，支持 RAG 检索院校信息、流式回复、会话记忆。
205. [ranlongyu/college_entrance](https://github.com/ranlongyu/college_entrance) · ★2 · Python — 重庆市高考分数线爬取
206. [RenHanbin/AndroidProject](https://github.com/RenHanbin/AndroidProject) · ★2 · Java — 大三项目实训（高考志愿填报助手升学问）让我看看是谁又没写注释
207. [RICK-INFINITY-COM/GaoKao-Advisor](https://github.com/RICK-INFINITY-COM/GaoKao-Advisor) · ★2 · HTML — 高考志愿填报AI助手开源精简版 | DeepSeek+本地知识库 | 瑞克无限Rick
208. [Rock-wj/scrapy](https://github.com/Rock-wj/scrapy) · ★2 · Java — 高考录取分数线数据抓取
209. [shengdabai/College-Major-Selector](https://github.com/shengdabai/College-Major-Selector) · ★2 · JavaScript — 高考志愿决策参考工具：上传任意省份录取数据，生成冲稳保推荐 + 内置 AI 大学专业顾问，纯静态零后端
210. [shiyihcc/zhiyuan](https://github.com/shiyihcc/zhiyuan) · ★2 · Python — 十一人的“高考志愿填报毕业生协助站”
211. [shiyuanyeming-hub/gaokao-volunteer-assistant](https://github.com/shiyuanyeming-hub/gaokao-volunteer-assistant) · ★2 · TypeScript — 雪碧志愿填报助手：聊天、志愿分析、恋与志愿挑战模式三合一的 Next.js 高考志愿互动工具
212. [Sirlanri/TNCEE-query](https://github.com/Sirlanri/TNCEE-query) · ★2 · Vue — 高考志愿填报查询平台
213. [skybird0714/blue-archive-gaokao](https://github.com/skybird0714/blue-archive-gaokao) · ★2 · — — 普通高等学校招生 全国统一考试 蔚蓝档案
214. [slok2024/gaokao](https://github.com/slok2024/gaokao) · ★2 · HTML — 高考志愿投档数据分析、检索与预测系统
215. [Sonease/GaoKao-Agent](https://github.com/Sonease/GaoKao-Agent) · ★2 · Python — This is an AI workspace designed for college admission planning in the Chinese mainland, supporting both Codex and Claude Code.…
216. [sxz1537/College_Select_System](https://github.com/sxz1537/College_Select_System) · ★2 · Java — 毕业设计，高考志愿填报模拟系统
217. [sxz799/college-select-system](https://github.com/sxz799/college-select-system) · ★2 · Java — 毕设项目 jsp+mysql 高考志愿模拟填报系统
218. [TexasLyn/zhejiang-gaokao-planner](https://github.com/TexasLyn/zhejiang-gaokao-planner) · ★2 · JavaScript — 面向浙江省高考考生的本地志愿管理工具，支持选科、查数据、排方案、模拟录取，全程浏览器本地运行
219. [Tianyi-Zhang-NKU/WanderInNKU](https://github.com/Tianyi-Zhang-NKU/WanderInNKU) · ★2 · C++ — 一款专为南开大学（NKU）高考招生季设计的集成化信息平台，旨在为考生、 家长及招生工作人员提供一站式服务。
220. [UniversitySystemTeam/University_Analysis_and_Recommendation_System](https://github.com/UniversitySystemTeam/University_Analysis_and_Recommendation_System) · ★2 · Vue — 最近 3 年的中国所有 985/211 高等院校的高考录取在各个省份的招生最低分数线及最低位次、各院校在各个省份的招生计划，各院校的生源分布情况、各个院校的专业分布、具体专业及其相应的录取分数线等大量数据，给出目标院校（中国所有 985/211…
221. [woh6k/Beijing-college-helper](https://github.com/woh6k/Beijing-college-helper) · ★2 · JavaScript — 一个帮助北京高考填志愿的小网页，数据用的李振涛版本的26年分数线预测
222. [xchaoslennon/EnrollmentSystem](https://github.com/xchaoslennon/EnrollmentSystem) · ★2 · — — 高考填报志愿&投档系统
223. [yediong/GAOKAO-Application-Recommend-System](https://github.com/yediong/GAOKAO-Application-Recommend-System) · ★2 · C — 华中科技大学人工智能与自动化学院22级大一课程《C语言课程设计》代码，基于BorlandC的高考志愿填报智能推荐系统，获双A评级
224. [yyl132465/gaokao-volunteer-system](https://github.com/yyl132465/gaokao-volunteer-system) · ★2 · Vue — 高考志愿填报辅助系统
225. [zipzou/college-selection](https://github.com/zipzou/college-selection) · ★2 · Java — 高校志愿填报
226. [zlp1241209793/gaokao](https://github.com/zlp1241209793/gaokao) · ★2 · JavaScript — 高考志愿填报
227. [Zxlove720/YueLiZhiXuan-Server](https://github.com/Zxlove720/YueLiZhiXuan-Server) · ★2 · Java — 跃鲤志选-基于SpringBoot+Vue实现的高考信息查阅及模拟志愿填报系统
228. [zycbuyao996/python](https://github.com/zycbuyao996/python) · ★2 · Python — 从山东省教育招生考试院爬取20年高考选考科目要求以及分数线
229. [1492422609/gaokaozhiyuan](https://github.com/1492422609/gaokaozhiyuan) · ★1 · JavaScript — 高考志愿填报记录更新进度
230. [16JL/class-assignment-system](https://github.com/16JL/class-assignment-system) · ★1 · HTML — 高校专业分流场景的志愿填报与统计管理系统：拖拽排序填报、实时统计大屏、Excel 导入导出（Node.js + Express + SQLite）
231. [alphayi/same-cn-university-com](https://github.com/alphayi/same-cn-university-com) · ★1 · HTML — 中国大学查询网站 - 985大学、211大学、双一流大学完整信息查询及高考志愿填报指南
232. [Andaluc1a/zhiyuantianba1](https://github.com/Andaluc1a/zhiyuantianba1) · ★1 · TypeScript — 你的志愿填报好伙伴，your good buddy,kind teacher,perfect friend
233. [anothersunset/zhiyuan1](https://github.com/anothersunset/zhiyuan1) · ★1 · Java — 智愿AI报考平台 - AI 辅助高考志愿填报（Spring Boot 3 + Vue 3 + MySQL/Redis/RocketMQ）
234. [anypossiblew/analyzing-number-of-entrance](https://github.com/anypossiblew/analyzing-number-of-entrance) · ★1 · JavaScript — 全国各省高考报考人数密度分析
235. [Appleqq/University](https://github.com/Appleqq/University) · ★1 · Dart — 全国大学录取分数线走势
236. [ares0x/axis-skill](https://github.com/ares0x/axis-skill) · ★1 · Python — Axis 志愿填报 skill
237. [b0bac/GaoKaoAdvisor](https://github.com/b0bac/GaoKaoAdvisor) · ★1 · Python — 这是一款基本有由AI生成的基于后台SKILL的高考志愿填报助手程序，属于作者在调研SKILL技术时候的测试项目
238. [baidudock/zhejiangzhiyuan](https://github.com/baidudock/zhejiangzhiyuan) · ★1 · Python — 浙江高考志愿与院校专业数据平台：以位次为唯一口径生成 80 个平行志愿冲稳保方案，把选科、体检、单科门槛等章程硬约束结构化；亦可查询院校、专业目录与已采集院校的就业质量（落实率、薪资、升学、专业相关度）。数据来自考试院、教育部与高校官网，缺失留空…
239. [Bazziga/SATOnlineAssistanceSystem](https://github.com/Bazziga/SATOnlineAssistanceSystem) · ★1 · — — 高考志愿填报在线辅助系统
240. [boom5497/sefRBhQX](https://github.com/boom5497/sefRBhQX) · ★1 · — — 2025计算机毕设一套(论文+源代码+数据库+演示视频)基于数据挖掘爬取的高考志愿推荐系统的设计与实现_3ri592gf.zip
241. [bysj2022NB/hadoop_spark_gaokao2024_rec](https://github.com/bysj2022NB/hadoop_spark_gaokao2024_rec) · ★1 · Python — 计算机毕业设计吊打答辩现场hadoop+spark知识图谱高考分数预测系统 高考志愿推荐系统 高考可视化大屏 高考大数据 高考数据分析 高考爬虫 大数据毕业设计 大数据毕设 机器学习 深度学习
242. [bysj2022NB/python25_gaokao_damoxing_hadoop_spark_hive](https://github.com/bysj2022NB/python25_gaokao_damoxing_hadoop_spark_hive) · ★1 · Python — 计算机毕业设计Spark+大模型高考推荐系统 知识图谱高考分数线预测 高考数据分析可视化 高考大数据 大数据毕业设计
243. [bysj2022NB/python25_gaokao_hadoop_spark](https://github.com/bysj2022NB/python25_gaokao_hadoop_spark) · ★1 · Python — 计算机毕业设计Hadoop+大模型高考推荐系统 高考分数线预测 知识图谱 高考数据分析可视化 高考大数据 大数据毕业设计 Hadoop 深度学习
244. [bzsjmz/gaokao-application-planner](https://github.com/bzsjmz/gaokao-application-planner) · ★1 · Python — 基于多年录取位次与个性化条件，进行高考院校专业筛选和冲稳保排序的可配置 Codex Skill
245. [caishengjie732-cpu/gaokao-advisor](https://github.com/caishengjie732-cpu/gaokao-advisor) · ★1 · Python — 高考志愿填报智能助手 Claude Code Skill
246. [canheihei/AI-Consultant](https://github.com/canheihei/AI-Consultant) · ★1 · HTML — AI志愿填报专属服务
247. [cauwen/KtiBlRgriY](https://github.com/cauwen/KtiBlRgriY) · ★1 · — — 【Java计算机毕业设计分享】基于数据挖掘的高考志愿推荐系统，MySQL Java开发 毕业设计 实战项目【附源码、文档报告、代码讲解】
248. [cchen8912-svg/An-explainable-Gaokao-university-and-major-matching-engine-](https://github.com/cchen8912-svg/An-explainable-Gaokao-university-and-major-matching-engine-) · ★1 · — — An explainable Gaokao university and major matching engine that combines admission analysis, major fit, employment prospects…
249. [ceevfs/ceevfs-web](https://github.com/ceevfs/ceevfs-web) · ★1 · JavaScript — 高考志愿填报系统前端
250. [ceevfs/ceevfs-webservice](https://github.com/ceevfs/ceevfs-webservice) · ★1 · JavaScript — 高考志愿填报系统后端
251. [changhongyang01/XF-gaokao](https://github.com/changhongyang01/XF-gaokao) · ★1 · — — XF风格高考志愿填报 Codex Skill，含专业红黑榜、近三年录取对照表、冲稳保评估
252. [CheenDing/WANJING](https://github.com/CheenDing/WANJING) · ★1 · TypeScript — 万径 WANJING｜面向高考志愿填报的 AI Agent 个性化教育探索与决策平台 —— 文档体系 + 微信小程序原型
253. [chux2012/-](https://github.com/chux2012/-) · ★1 · SCSS — 根据一模分数，对照去年的录取分数，列出可报考的院校
254. [cixiy1/Volnex](https://github.com/cixiy1/Volnex) · ★1 · HTML — 这是一个高考填报助手，可以下载高校数据于本地并分析，软件提供了数据源。Volnex由Flutter开发
255. [criwits/gaokao-admission-emulator](https://github.com/criwits/gaokao-admission-emulator) · ★1 · C — 使用 C 语言编写的高考录取模拟程序。
256. [cszmzh/2020-voluntary-reporting-backend](https://github.com/cszmzh/2020-voluntary-reporting-backend) · ★1 · Java — 此项目为学生填报志愿管理系统后台，基于2020实战授课的原型项目改进
257. [CYY-real/gaokao-plan-zhejiang](https://github.com/CYY-real/gaokao-plan-zhejiang) · ★1 · — — 浙江高考志愿填报方案生成器
258. [Darren2026-ai/gaokao-voluntee](https://github.com/Darren2026-ai/gaokao-voluntee) · ★1 · JavaScript — 高考志愿填报系统
259. [debugzhao/jin-guide](https://github.com/debugzhao/jin-guide) · ★1 · Python — 问津Agent，辅助高考填报志愿的Agent
260. [Diver001/zhiyuanhelp](https://github.com/Diver001/zhiyuanhelp) · ★1 · JavaScript — 聚志愿-高考志愿填报
261. [dongdonga11/art-volunteer](https://github.com/dongdonga11/art-volunteer) · ★1 · Python — 艺术生志愿填报系统
262. [Dzz2004/volunteer_app](https://github.com/Dzz2004/volunteer_app) · ★1 · Python — streamlit交互高考志愿填报系统。
263. [eighteen231018/consultant](https://github.com/eighteen231018/consultant) · ★1 · HTML — 智能高考填报助手
264. [eighteendreamer/EduAgent](https://github.com/eighteendreamer/EduAgent) · ★1 · Python — 张雪峰Agent-为广大学子做考研、考公、高考建议
265. [Eversleeping/my-choice](https://github.com/Eversleeping/my-choice) · ★1 · JavaScript — 一个高考志愿意向填报网站，目前只有广东数据
266. [eyawang3372/gaokao-volunteer](https://github.com/eyawang3372/gaokao-volunteer) · ★1 · HTML — 四川高考志愿填报辅助系统：471所院校+1041专业组+166所院校专业评级
267. [falcoco/college-assistant](https://github.com/falcoco/college-assistant) · ★1 · Java — 高校报考助手
268. [Fankekeke/volunteer_ai_cos](https://github.com/Fankekeke/volunteer_ai_cos) · ★1 · Vue — 基于Springboot与Vue的高考志愿填报 AI分析系统、知识库学校专业匹配、AI智能分析建议
269. [farmost-beep/k2-shanghai-gaokao](https://github.com/farmost-beep/k2-shanghai-gaokao) · ★1 · HTML — 科二代·上海高考选校决策路径 | USTC校友子女专属志愿填报框架
270. [feicijibi-1/gaokao-pro](https://github.com/feicijibi-1/gaokao-pro) · ★1 · JavaScript — 高考志愿智能推荐：按分数/位次/选科推荐大学与专业，冲稳保分档 + 找专业/找排名/策略包
271. [fjx13038033078/ruoyi-CEES](https://github.com/fjx13038033078/ruoyi-CEES) · ★1 · Java — 面向高考考生的智能志愿填报系统，采用10W+湖南省真实高考录取数据，融合协同过滤推荐、霍兰德职业兴趣测评与历年投档数据，提供冲稳保志愿推荐和可视化数据看板。
272. [fourkingsorg/College-Entrance-Resource](https://github.com/fourkingsorg/College-Entrance-Resource) · ★1 · — — 高考志愿项目资源仓库
273. [GitName21/CollegeAspiration](https://github.com/GitName21/CollegeAspiration) · ★1 · JavaScript — 高考志愿填报小程序
274. [GraduationDesignCode/10900ssm](https://github.com/GraduationDesignCode/10900ssm) · ★1 · Java — ssm高考志愿选择辅助系统，计算机毕业设计，毕设，Java毕业设计，SpringBoot，SSM，小程序，Java，PHP
275. [GTdim7/xuefeng-skill](https://github.com/GTdim7/xuefeng-skill) · ★1 · Python — 高考志愿辅助分析 Codex Skill，内置历史录取数据，仅供参考，最终以官方信息为准。
276. [haoge-works/college_admission_system](https://github.com/haoge-works/college_admission_system) · ★1 · Python — 一个高考志愿填报分析系统，创新性的自适应学习预测引擎。
277. [harrylabsj/gaokao-application](https://github.com/harrylabsj/gaokao-application) · ★1 · Python — 高考志愿填报助手：Agent skill for cautious mainland China Gaokao college application planning
278. [heronerar/OpenGaokao](https://github.com/heronerar/OpenGaokao) · ★1 · Python — Source-available Gaokao recommendation toolkit. Personal noncommercial use only; commercial or competing use requires a…
279. [Herry-Joe/GK-volunteer-helper](https://github.com/Herry-Joe/GK-volunteer-helper) · ★1 · JavaScript — 专为贵州高考生志愿填报服务，个人vibe coding项目，喜欢就点个star吧
280. [HH-web-8/weifang-zhiyuan](https://github.com/HH-web-8/weifang-zhiyuan) · ★1 · HTML — 潍坊中高考志愿规划平台
281. [honestAnt/sh-high-school-scraper](https://github.com/honestAnt/sh-high-school-scraper) · ★1 · Python — 上海高中数据收集系统（录取分数线、升学率）
282. [hotofudo/edu_agent](https://github.com/hotofudo/edu_agent) · ★1 · Python — 一个基于 DeepSeek LLM + 工具调用 的 AI Agent，帮助用户查询高考/考研院校专业信息，支持 CLI 和 Web 两种交互方式。
283. [hrj-11055/gaokao-zhiyuan-agents](https://github.com/hrj-11055/gaokao-zhiyuan-agents) · ★1 · Python — 高考志愿填报 Agent
284. [hvrrgfe/bidaikeu](https://github.com/hvrrgfe/bidaikeu) · ★1 · HTML — 高考帮 · 志愿填报助手（笔袋复刻）— 高考数据+志愿填报+心理测评，全免费纯前端网页应用
285. [iChipOwO/shandong-admission-history-query](https://github.com/iChipOwO/shandong-admission-history-query) · ★1 · TypeScript — 山东高考往届录取信息查询工具：离线查询山东普通类常规批投档数据、学校排名、学科评估和志愿报告。
286. [immaotianyi/gaokao-volunteer-v2](https://github.com/immaotianyi/gaokao-volunteer-v2) · ★1 · Python — 高考志愿狙击手 - AI驱动的高考志愿填报Web应用
287. [Imurs8/score2025](https://github.com/Imurs8/score2025) · ★1 · JavaScript — 2025 高考分数线 ECharts 可视化
288. [inmis/Adnsms](https://github.com/inmis/Adnsms) · ★1 · HTML — 《招生管理系统》适用于各大民办高校招生报名、学生注册、学生缴费、成绩管理、统计学生信息等操作。提供完全独立的数据库系统，操作简单，容易上手，科学的管理方法会给您带来无限的效益，该管理软件将是您明智的选择。 《招生管理系统》包括如下功能模块：…
289. [inmis/Aueerms](https://github.com/inmis/Aueerms) · ★1 · HTML — 《成人高考报名管理系统》是专门为高考报名处及各大高校报名开发的一款管理软件，该软件界面设计简洁、美观其人性化的管理可以使用户用轻易上手，提升服务质量，提高工作效率。科学的管理方法会给您带来无限的效益，该管理软件将是您明智的选择。 软件包括如下功能：…
290. [itcoderyhl/postgraduate-server](https://github.com/itcoderyhl/postgraduate-server) · ★1 · HTML — 基于springboot+vue前后端分离的考研信息管理系统，系统包含管理员、学校、学生角色，功能如下： 管理员：首页（录取人数图表统计；报考人数柱状图统计）；用户管理；学校管理；专业管理；历年分数；志愿管理（第一志愿…
291. [jahnfrens/KAdXYGObMG](https://github.com/jahnfrens/KAdXYGObMG) · ★1 · — — 【Python计算机毕业设计分享】基于Python的高考分数线爬取分析系统，MySQL Python开发 毕业设计 实战项目【附源码、文档报告、代码讲解】
292. [jahnfrens/UDmrDcwWLM](https://github.com/jahnfrens/UDmrDcwWLM) · ★1 · — — 【Python计算机毕业设计分享】基于Python的高考分数线爬取分析系统，MySQL Python开发 毕业设计 实战项目【附源码、文档报告、代码讲解】
293. [Jcy95/zhangxuefeng-skill](https://github.com/Jcy95/zhangxuefeng-skill) · ★1 · — — 张雪峰.skill — 张雪峰的认知操作系统。高考志愿/考研/职业规划的实战思维框架。由女娲.skill生成。
294. [jiachaoxiong/gkzy](https://github.com/jiachaoxiong/gkzy) · ★1 · JavaScript — 高考志愿填报模拟系统
295. [JZsushiyu/gaokao-form](https://github.com/JZsushiyu/gaokao-form) · ★1 · HTML — 高考志愿填报系统
296. [karsh482/Gaokao](https://github.com/karsh482/Gaokao) · ★1 · Python — 基于 RAG、Agent、NL2SQL 与 Query Routing 的高考领域开源 AI 研究计划，聚焦某省高考数据工程、智能检索与教育智能体评测。
297. [KeepNever/AI-College-Admissions-Advisor](https://github.com/KeepNever/AI-College-Admissions-Advisor) · ★1 · TypeScript — AI 高考志愿填报助手 | React + Express + Prisma + DeepSeek 全栈项目（含简历级项目文档）
298. [kevinyang11101gg/FjGVLcKr](https://github.com/kevinyang11101gg/FjGVLcKr) · ★1 · — — 基于SSM的志愿填报辅助系统，主要用途是为考生提供高效、精准的志愿填报指导。核心功能包括：根据考生成绩、兴趣、意向等多维度数据，智能推荐合适的高校及专业；提供各大高校历年录取数据对比分析，助力考生全面了解录取趋势；实现志愿模拟填报，提前评估录取概率…
299. [kevinyang11101gg/hMIKDoGm](https://github.com/kevinyang11101gg/hMIKDoGm) · ★1 · — — 基于SSM的志愿选择辅助系统，主要针对考生提供志愿填报指导服务。核心功能包括考生个人信息管理、兴趣能力评估、专业推荐与匹配、志愿策略生成等，旨在解决考生在志愿选择时的迷茫与不确定性。系统通过分析考生个人特点及市场需求，提供科学的志愿填报建议…
300. [KeWang0622/gaokao-skill](https://github.com/KeWang0622/gaokao-skill) · ★1 · JavaScript — 高考AI导师 — 考生与家长的备考技能。31省分省配置、跨学科知识图谱（学生说物理错、它指出根因在数学）、模拟考、志愿填报、心理支持。所有政策内容三级出处标注，热线号码有 CI 白名单。
301. [kylin-l/gaokao-volunteer-skill](https://github.com/kylin-l/gaokao-volunteer-skill) · ★1 · JavaScript — 高考志愿填报统一入口：评估已有志愿表、从零生成冲稳保推荐、引导式专业发现、 社会现实对照与6维职业解读。自动识别用户意图并路由。Use when 高考志愿、志愿填报、 报志愿、选专业、冲稳保、志愿评估、志愿表审核、不知道填什么、多少分能上、 推荐学校…
302. [l00c00l/BigData_Gaokao_Assisting](https://github.com/l00c00l/BigData_Gaokao_Assisting) · ★1 · — — 大数据高考志愿填报
303. [LeBW/preference-selection-system](https://github.com/LeBW/preference-selection-system) · ★1 · Vue — 志愿填报系统
304. [lencamo/university-intention](https://github.com/lencamo/university-intention) · ★1 · Vue — 高考智能填报推荐系统（H5）
305. [liangmingyue66-beep/DSE-connect](https://github.com/liangmingyue66-beep/DSE-connect) · ★1 · Python — 根据香港教育局《香港中学文凭考试学生计划 内地高校招收指南》中的数据，搭建对话查询工具。可以以对话方式查询高校分数线，给出志愿填报意见
306. [liuguanghui0226/gaokao-zhiyuan-site](https://github.com/liuguanghui0226/gaokao-zhiyuan-site) · ★1 · JavaScript — 全国高考志愿填报与院校专业推荐系统，按省加载官方证据数据
307. [Liulianghe-mk/GaoKaoZhiYuan](https://github.com/Liulianghe-mk/GaoKaoZhiYuan) · ★1 · TypeScript — 面向高考考生的 AI 择校与志愿推荐 Web 原型。项目通过考生分数、位次、选科、城市和专业偏好生成“冲、稳、保”志愿草案，并由 DeepSeek 或本地兜底逻辑解释推荐依据、风险提醒和核验建议。
308. [LLH2019/College-entrance-recommendation-system](https://github.com/LLH2019/College-entrance-recommendation-system) · ★1 · — — 基于大数据分析的高考推荐系统
309. [loggeding/jiyu-admin-8ef](https://github.com/loggeding/jiyu-admin-8ef) · ★1 · JavaScript — (免费分享)基于SSM框架的民宿预订管理系统设计与实现+vue-基于java的珠宝购物网站系统的建设+jsp-班级事务管理系统-大健康老年公寓管理系统-高校课程评价系统-公廉租房维保系统--论文-高考志愿选择辅助系统-大学生第二课堂学分成绩活动报名vue-…
310. [LuChunQi/english-boost](https://github.com/LuChunQi/english-boost) · ★1 · Shell — 上海高考英语提分计划 — 每日练习 & 答案解析
311. [luojike/gaokaofenshuxian](https://github.com/luojike/gaokaofenshuxian) · ★1 · Python — Predictor of admission scores of the National Matriculation Test
312. [lvmou-123/gaokao_school_project-app](https://github.com/lvmou-123/gaokao_school_project-app) · ★1 · JavaScript — 高考志愿助手app端
313. [lvmou-123/gaokao_school_project-web](https://github.com/lvmou-123/gaokao_school_project-web) · ★1 · Vue — 高考志愿助手web端
314. [Lyhaa980/lang-chain-4j-demo](https://github.com/Lyhaa980/lang-chain-4j-demo) · ★1 · HTML — 基于 LangChain4j 的 AI 志愿填报咨询助手：Redis 会话记忆 + RAG 知识检索 + Tool Calling 预约
315. [lyu564971-sketch/gaokao-skill](https://github.com/lyu564971-sketch/gaokao-skill) · ★1 · Python — 现实主义高考志愿诊断终端 — Agentic Protocol 先查后答，绝不凭训练语料编薪资
316. [lyzz-096/gaokao-volunteer-advisor](https://github.com/lyzz-096/gaokao-volunteer-advisor) · ★1 · Python — 一个自制的全流程高考志愿报名系统，从咨询，择校到输出报告，希望可以帮助到大家
317. [Ma-Tao007/c00165-ssm-gaokaozhiyuan](https://github.com/Ma-Tao007/c00165-ssm-gaokaozhiyuan) · ★1 · — — 这是一个基于ssm的高考志愿辅助填报系统 本系统分为前台系统模块、后台管理员模块以及后台学生模块 前台系统模块：当游客打开系统的网址后，首先看到的就是首页界面。在这里，游客能够看到高考志愿辅助填报系统的导航条显示首页、高校信息、招生信息、交流论坛…
318. [ma-yeu-wen369/gkzytb](https://github.com/ma-yeu-wen369/gkzytb) · ★1 · — — 高考志愿填报助手，提供院校推荐、分数匹配等功能
319. [MaFar5B/Gaokao](https://github.com/MaFar5B/Gaokao) · ★1 · C# — 志愿填报推荐
320. [Maoshuyong/gaokao-agent-backend](https://github.com/Maoshuyong/gaokao-agent-backend) · ★1 · Python — 高考志愿填报数据服务后端 - 院校查询/录取概率计算
321. [maweicong/Langchain4j](https://github.com/maweicong/Langchain4j) · ★1 · HTML — 高考志愿填报顾问
322. [MayBe112358/zhangxuefeng-marathon](https://github.com/MayBe112358/zhangxuefeng-marathon) · ★1 · JavaScript — 高考冲刺跑酷 · 张雪峰马拉松 — 网页 HTML5 Canvas 跑酷小游戏（电脑/手机自适应）
323. [mch880/gaokao](https://github.com/mch880/gaokao) · ★1 · — — 2023-2026年广东高考投档分数线查询工具（本科+专科）
324. [mear9713/gaokao](https://github.com/mear9713/gaokao) · ★1 · TypeScript — 用户输入高考信息后，系统输出一张院校专业匹配度推荐表，推荐表按照匹配度从高到低排序。用户点击表格中的某一行后，可以展开查看该院校和专业的详细信息，包括保研率、学院政策、奖学金政策、成绩计算方式、毕业要求、升学去向等内容。系统还需要支持同类专业横向对比…
325. [melodyjerry/GaokaoWX](https://github.com/melodyjerry/GaokaoWX) · ★1 · — — 高考志愿通 微信小程序
326. [mmdxcyxxztf/tianbao_system](https://github.com/mmdxcyxxztf/tianbao_system) · ★1 · — — 志愿填报系统
327. [MWang-TS/gaokaoapply](https://github.com/MWang-TS/gaokaoapply) · ★1 · TypeScript — 高考志愿填报（目前支持上海高考）
328. [mysterywilsonchan/gaokao-volunteer-planner](https://github.com/mysterywilsonchan/gaokao-volunteer-planner) · ★1 · — — 创建有数据来源支撑的中文高考志愿填报规划网页和报告
329. [myysophia/dream-bridge-web](https://github.com/myysophia/dream-bridge-web) · ★1 · Vue — 高考志愿填报前端
330. [nafisehkosar44-rgb/gaokao-score-data](https://github.com/nafisehkosar44-rgb/gaokao-score-data) · ★1 · — — 高考一分一段表数据库 | 全国各省市、各年份、多科类完整数据 | Excel/CSV/SQLite 格式 | 志愿填报必备
331. [NanCheng-L/XuefengAgent-Desktop](https://github.com/NanCheng-L/XuefengAgent-Desktop) · ★1 · Vue — 雪峰Agent桌面版 — AI高考志愿顾问 | 基于 xuefeng-agent 改造的 Tauri 2 桌面应用
332. [onlyoneneo/zhejiang-gaokao-2026](https://github.com/onlyoneneo/zhejiang-gaokao-2026) · ★1 · HTML — 浙江省2026年高考志愿填报智能助手
333. [Paulownia-rain/pku-ai-admission](https://github.com/Paulownia-rain/pku-ai-admission) · ★1 · Python — 用于以通班为代表的北京大学智能学科高考招生的skill
334. [pcz17631455825-dev/Chinese-GaoKao-zhiyuan](https://github.com/pcz17631455825-dev/Chinese-GaoKao-zhiyuan) · ★1 · HTML — 志愿智选 - 高考志愿填报系统
335. [phn29/Jackpengs](https://github.com/phn29/Jackpengs) · ★1 · HTML — 高考志愿填报辅助系统
336. [qflmyh/College-Entrance-Exam-Application-Multi-Agent-Assistant-System](https://github.com/qflmyh/College-Entrance-Exam-Application-Multi-Agent-Assistant-System) · ★1 · Python — 基于QoderWork实现的高考志愿填报多智能体助手系统|赛道八「多 Agent 编排挑战」
337. [qingquan-maker/beijing-gaokao](https://github.com/qingquan-maker/beijing-gaokao) · ★1 · Python — 北京高考志愿录取数据查询（历年分数/位次/招生计划/难度标注）
338. [RealForce1024/ShengXue-Agent](https://github.com/RealForce1024/ShengXue-Agent) · ★1 · — — 专注于升学方向建议的AI顾问专家，涵盖中考、高考与考研等升学方面，很多知识库与数据来自于亲爱的张雪峰老师，你可以理解为张雪峰老师的AI化身
339. [rinmashiro0529/-.skill](https://github.com/rinmashiro0529/-.skill) · ★1 · — — 丢给Claude Code即可获取全方位多层次的高考志愿院校推荐
340. [RongLiXu/gaokao](https://github.com/RongLiXu/gaokao) · ★1 · — — 高考志愿
341. [rootazero/xiaoya-gaokao](https://github.com/rootazero/xiaoya-gaokao) · ★1 · HTML — 小雅高考志愿填报系统 — 静态志愿填报工具 + 全国31省真实高考投档线数据集(419092条)
342. [Royelau76/gaokao-decision-system-BK-](https://github.com/Royelau76/gaokao-decision-system-BK-) · ★1 · Python — 云志选 - 云南高考志愿决策系统
343. [sankforever/gkcx](https://github.com/sankforever/gkcx) · ★1 · Python — 江西省高考录取和成绩查询脚本
344. [sarry12227/pathway-atlas](https://github.com/sarry12227/pathway-atlas) · ★1 · Python — 多元星途：一题一问，帮学生和家长看清学校、专业与多元升学选择。查证公开资料，在对话中讲清理由、限制和下一步行动。
345. [sc-oss/art-mentor](https://github.com/sc-oss/art-mentor) · ★1 · Python — 艺术生志愿填报 Agent 系统（LangGraph + FastAPI + Vue3）
346. [School-Robot/ZhiYuanChaXun](https://github.com/School-Robot/ZhiYuanChaXun) · ★1 · JavaScript — 为高考考生提供志愿查询功能，欢迎更多学校加入
347. [scottli139/beijing-gaokao-scores](https://github.com/scottli139/beijing-gaokao-scores) · ★1 · Python — 北京高考本科普通批投档线数据 Beijing Gaokao Undergraduate Admission Scores (2023-2026)
348. [shuolsure/admission-agent](https://github.com/shuolsure/admission-agent) · ★1 · Python — 高考志愿推荐 Agent · 张雪峰人格 · EvoMap GEP-A2A · LongCat-Flash-Chat
349. [shynloc/2026-gaokao-english](https://github.com/shynloc/2026-gaokao-english) · ★1 · JavaScript — 2026年高考英语冲刺计划
350. [simawhb/gaokao-database-review](https://github.com/simawhb/gaokao-database-review) · ★1 · Python — 高考数据库代码审查-高考志愿填报数据分析
351. [slok2024/chongqing](https://github.com/slok2024/chongqing) · ★1 · HTML — 重庆市高考志愿投档数据分析、检索与预测系统
352. [slok2024/luqu](https://github.com/slok2024/luqu) · ★1 · HTML — 山东省高考志愿投档录取核对系统
353. [sol-walker00/-](https://github.com/sol-walker00/-) · ★1 · Python — 张雪峰老师永远离开了我们，但他的方法论不该消失。ReAct智能体架构，内置31省高考数据+49专业分析+10条核心方法论。帮每一个迷茫的普通家庭孩子，继续听到那句"我跟你说实话"。
354. [sunnyxuan007/Companion-learning-intelligent-agent](https://github.com/sunnyxuan007/Companion-learning-intelligent-agent) · ★1 · Python — 本项目打造大模型驱动伴学智能体为核心、统一对话入口的 “学 — 报” 一体化辅助系统，将自学辅助、志愿填报封装为可调用技能模块，搭建多智能体协作架构，实现学生从日常学习到升学决策全周期陪伴。
355. [szx-cdd/mingdeng-volunteer](https://github.com/szx-cdd/mingdeng-volunteer) · ★1 · TypeScript — 高考志愿填报智能辅助系统 — AI + RAG 知识库驱动
356. [tangpanpan23/GaokaoAiVision](https://github.com/tangpanpan23/GaokaoAiVision) · ★1 · Go — GaokaoAiVision【高考志愿填报先知】-AI志愿填报引擎。高考志愿填报服务的基石，主要解决“能不能考上”的问题。基于官方数据，提供精准匹配和AI解读
357. [ThanatosXingYu/shandong-2026-gaokao-plan-ocr](https://github.com/ThanatosXingYu/shandong-2026-gaokao-plan-ocr) · ★1 · Python — 山东省2026年普通高校招生计划（大绿本）PDF OCR 解析与 Excel 数据校验工具
358. [tianyantao/auto_test_tools](https://github.com/tianyantao/auto_test_tools) · ★1 · Python — 志愿填报相关业务测试工具
359. [tking007/ai-college-admission-assistant](https://github.com/tking007/ai-college-admission-assistant) · ★1 · JavaScript — AI 高考志愿填报辅助系统：Qwen、Text-to-SQL、Django 与院校专业推荐
360. [tomlen045/zhiyuanxing](https://github.com/tomlen045/zhiyuanxing) · ★1 · Python — 志愿星 - 高考志愿填报智能分析平台: 位次锚定冲稳保推荐/提分ROI规划/就业百科. 广东2022-2026全量真实数据. 在线: zhiyuanxing.pages.dev
361. [trdhy0217/guokao-score-trends](https://github.com/trdhy0217/guokao-score-trends) · ★1 · TypeScript — 本项目旨在构建一个基于 GitHub Pages 部署的国考历年岗位分数线查询与趋势分析平台。 实现多年度数据整合、岗位精准检索、历年分数线趋势对比及交互式可视化展示，为用户提供直观、高效、便捷的国考岗位分数线查询服务。
362. [Tuligeee/gaokao](https://github.com/Tuligeee/gaokao) · ★1 · Java — springboot+vue的高考志愿填报辅助
363. [Userwly2001/xuefeng-agent](https://github.com/Userwly2001/xuefeng-agent) · ★1 · HTML — 学峰Agent - 高考志愿填报智能助手
364. [Usolllll/SunPath](https://github.com/Usolllll/SunPath) · ★1 · Vue — 阳光高考志愿智能填报系统大作业
365. [wallace080905-gif/gaokao-data-toolkit](https://github.com/wallace080905-gif/gaokao-data-toolkit) · ★1 · Java — 把各省高考招生计划 PDF（含纯扫描件）批量解析成标准表格，附中文校名/专业名脏数据归一库
366. [wangmengge1987-maker/gaokao-volunteer-gd](https://github.com/wangmengge1987-maker/gaokao-volunteer-gd) · ★1 · Python — 广东高考志愿智能推荐系统
367. [wangwanding90-eng/resume-screener-ai](https://github.com/wangwanding90-eng/resume-screener-ai) · ★1 · TypeScript — 当前版本简介 这是 简历筛筛看 v1.0.0，一个本地优先的 AI 简历筛选开源 MVP。 核心能力： 创建筛选任务，粘贴 JD 后提取硬性条件和软性条件 支持 PDF / DOCX / 图片简历上传 PDF 文本层解析、DOCX 文本提取、图片 OCR…
368. [wanziming12/-](https://github.com/wanziming12/-) · ★1 · — — 30个省份的高考录取信息数据集
369. [whmnoe4j/collegeShow](https://github.com/whmnoe4j/collegeShow) · ★1 · HTML — 高考填报志愿
370. [wu9506040-lab/-agent](https://github.com/wu9506040-lab/-agent) · ★1 · — — 一个高考志愿填报agent，可参考
371. [wuzhao815/gaokao-zhiyuan](https://github.com/wuzhao815/gaokao-zhiyuan) · ★1 · JavaScript — 阳光志愿 · 高考志愿填报服务平台
372. [WYZAAACCC/gaokao-evidence-skill](https://github.com/WYZAAACCC/gaokao-evidence-skill) · ★1 · Python — 证据驱动的高考志愿推荐系统 — Claude Code Skill，零基础设施即插即用
373. [wzekin/college_check](https://github.com/wzekin/college_check) · ★1 · Python — 自动查询高考录取结果
374. [XiaoHao-Engineering/gaokao-advisor](https://github.com/XiaoHao-Engineering/gaokao-advisor) · ★1 · HTML — 高考志愿填报助手
375. [Xiehd-lym/SeirMengRuoYiProject](https://github.com/Xiehd-lym/SeirMengRuoYiProject) · ★1 · JavaScript — 基于Rouyi[不分离版本thymleaf]搭建的系统，子项目包括但是不限于：高考志愿填报系统、工业出货决策系统、学生信息管理系统、员工薪资管理系统、慢性病管理系统等
376. [XinXing3/University_Analysis_and_Recommendation_System](https://github.com/XinXing3/University_Analysis_and_Recommendation_System) · ★1 · Vue — 最近 3 年的中国所有 985/211 高等院校的高考录取在各个省份的招生最低分数线及最低位次、各院校在各个省份的招生计划，各院校的生源分布情况、各个院校的专业分布、具体专业及其相应的录取分数线等大量数据，给出目标院校（中国所有 985/211…
377. [xvjin666/shandong-gaokao-volunteer-planner](https://github.com/xvjin666/shandong-gaokao-volunteer-planner) · ★1 · Python — A local-first Shandong Gaokao volunteer planning tool based on rank conversion, historical admission data, and explainable…
378. [yahwsit/gaokao-helper](https://github.com/yahwsit/gaokao-helper) · ★1 · Python — 高考中外合办项目志愿筛选系统 - 数据+分析+推荐报告
379. [yangqinxian1999-netizen/gaokao-arbitrage](https://github.com/yangqinxian1999-netizen/gaokao-arbitrage) · ★1 · — — 高考中低分考生信息差套利工具——不是稳冲保方案生成器，而是专挖被市场忽视的降分/捡漏政策路径。覆盖全国12条通用政策+省本级特色项目，联网搜索最新分数线和招生计划。
380. [yaobinggt/volunteer](https://github.com/yaobinggt/volunteer) · ★1 · Vue — 高考志愿模拟填报
381. [yaodingw/ceeas](https://github.com/yaodingw/ceeas) · ★1 · CSS — 高考志愿填报查询辅助系统
382. [YaoZhejie/risingpath_admin_frontend](https://github.com/YaoZhejie/risingpath_admin_frontend) · ★1 · Vue — 浙江专升本辅助填报志愿管理员前台
383. [YaoZhejie/risingpath_zsb_backend](https://github.com/YaoZhejie/risingpath_zsb_backend) · ★1 · Java — 浙江专升本辅助填报志愿后台
384. [YaoZhejie/risingpath_zsb_frontend](https://github.com/YaoZhejie/risingpath_zsb_frontend) · ★1 · Vue — 浙江专升本辅助填报志愿用户前台
385. [ycxukun/jiangsu-gaokao-search](https://github.com/ycxukun/jiangsu-gaokao-search) · ★1 · JavaScript — 江苏高考招生计划静态查询网页
386. [YD13139/HeBeigaokao](https://github.com/YD13139/HeBeigaokao) · ★1 · Python — 河北高考志愿推荐系统 · Flask + MySQL + 原生 JS
387. [yinzilanyw/consultant](https://github.com/yinzilanyw/consultant) · ★1 · HTML — 基于LangChain4j的智能志愿填报AI顾问
388. [ylscj/exam](https://github.com/ylscj/exam) · ★1 · TSQL — 山东省高考志愿辅助决策系统
389. [yltrcc/volunteersys](https://github.com/yltrcc/volunteersys) · ★1 · JavaScript — 高考志愿系统
390. [ymzhang-cs/Gaokao-data-collation-new](https://github.com/ymzhang-cs/Gaokao-data-collation-new) · ★1 · Python — 面向对象重制版，对江苏教育考试院上高考院校数据进行格式整理
391. [yokiyokiyoki/admission-ticket-css](https://github.com/yokiyokiyoki/admission-ticket-css) · ★1 · HTML — :goat:css画的高考准考证
392. [young-zy/aspiration](https://github.com/young-zy/aspiration) · ★1 · Kotlin — 高考志愿填报系统(开发中) spring boot + kotlin + web flux + r2dbc
393. [yu-wubbalubbadubdub/Guangdong-college-application-skill](https://github.com/yu-wubbalubbadubdub/Guangdong-college-application-skill) · ★1 · Python — 本skill收集了广东省近三年来的高考院校录取分数线及相应招生政策，专门针对26年考生提供针对性和个性化的高考志愿填报策略
394. [yueguangdoufu/Gaokaozyfz](https://github.com/yueguangdoufu/Gaokaozyfz) · ★1 · Java — 基于SpringBoot的Web项目后端，使用了Mybatis逆向工程，意图帮助高考生查询院校信息。前端可在我的Github中早到一个关于高考描述的Vue项目
395. [yueguangdoufu/vue-demo-gkfz-](https://github.com/yueguangdoufu/vue-demo-gkfz-) · ★1 · Vue — 第一个vue前端项目，高考志愿辅助
396. [YX-NAS/gaokao-project](https://github.com/YX-NAS/gaokao-project) · ★1 · JavaScript — 北京2026高考志愿填报系统 - 历年数据查询 + 智能推荐 + 模拟填报
397. [yyiyun785/2027-liaoning-computer-group](https://github.com/yyiyun785/2027-liaoning-computer-group) · ★1 · HTML — 辽宁专升本（2027·计算机组）备考助手：77条考点精讲 · 316道练习题 · 英语单词本（每日打卡/自测解析/可导入）· 2026录取分数线 · Word/PDF真题导入。PC(Electron) + 安卓(APK) + 网页版三端。⚠️…
398. [Z-Pine/Zhiyuan](https://github.com/Z-Pine/Zhiyuan) · ★1 · Dart — 高考志愿填报助手 - 智能推荐系统
399. [zane-zjn/gkzy](https://github.com/zane-zjn/gkzy) · ★1 · Vue — 高考志愿推荐以及高考信息查询
400. [zap520/shandong-gaokao-volunteer](https://github.com/zap520/shandong-gaokao-volunteer) · ★1 · — — 山东省高考志愿填报助手 — 基于2025年官方投档数据的96志愿智能推荐，支持冲稳保梯度分配与重点班型识别
401. [zbbsdsb/gaokao-skill](https://github.com/zbbsdsb/gaokao-skill) · ★1 · — — 高考加油！（才怪）张雪峰老师，巧乐兹
402. [ZedongJia/College-Helper](https://github.com/ZedongJia/College-Helper) · ★1 · JavaScript — 基于知识图谱和LLM的志愿填报辅助系统（企业实训）
403. [zengzaozao27-alt/ZheGeZhiYuan.com](https://github.com/zengzaozao27-alt/ZheGeZhiYuan.com) · ★1 · HTML — 本工具基于浙江省教育考试院公开数据整理，仅供志愿填报参考。最终录取结果以各高校官方招生章程及浙江省教育考试院公布为准。
404. [zf766045962/edu-education](https://github.com/zf766045962/edu-education) · ★1 · Java — 高考志愿填报辅导系统
405. [zgsddzwj/cee-assistant](https://github.com/zgsddzwj/cee-assistant) · ★1 · Python — 高考志愿填报AI助手 - 基于深度学习和大数据的智能志愿填报系统，帮助您或您的孩子辅助咨询高考志愿填报相关的问题，助您或孩子能进入自己理想的大学。
406. [zhanyuyue7-dotcom/gaokao-volunteer-advisor](https://github.com/zhanyuyue7-dotcom/gaokao-volunteer-advisor) · ★1 · — — 位次优先、证据驱动、风险可解释的高考志愿填报 Codex Skill
407. [zhouweiang/GAOKAO](https://github.com/zhouweiang/GAOKAO) · ★1 · — — 高考得分后针对自己的分数进行报名喜欢适合的院校
408. [zhuima/gaokao-zhiyuan](https://github.com/zhuima/gaokao-zhiyuan) · ★1 · JavaScript — 高考志愿填报、志愿填报、高校专业选择、高校选择
409. [zlandwen/gaokao-advisor](https://github.com/zlandwen/gaokao-advisor) · ★1 · Python — 🧠 雪峰人AI升学顾问 - 基于张雪峰思维体系的高考升学规划AI
410. [zongweiyang/gaokaozhiyuan](https://github.com/zongweiyang/gaokaozhiyuan) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
411. [zycbuyao996/wechat-applet](https://github.com/zycbuyao996/wechat-applet) · ★1 · JavaScript — 山东高考志愿报考推荐微信小程序，即本科毕业设计
412. [zzqmp/gaokao-ZY](https://github.com/zzqmp/gaokao-ZY) · ★1 · JavaScript — 高考志愿填表助手
413. [00SUN002/CollegeEntranceExaminationVoluntaryRecommendationSystem](https://github.com/00SUN002/CollegeEntranceExaminationVoluntaryRecommendationSystem) · ★0 · Vue — 系统开发综合训练——高考志愿填报系统
414. [0912io/gaokao-agent](https://github.com/0912io/gaokao-agent) · ★0 · Python — Multi-agent collaborative decision framework for college admission
415. [0x789/GK](https://github.com/0x789/GK) · ★0 · — — 高考志愿
416. [1010308952/volunteer](https://github.com/1010308952/volunteer) · ★0 · Java — 高考志愿填报系统
417. [1205636747-hub/college-volunteer-system](https://github.com/1205636747-hub/college-volunteer-system) · ★0 · Python — 高考志愿推荐系统
418. [1206660/xicheng-xiaoshengchu](https://github.com/1206660/xicheng-xiaoshengchu) · ★0 · TypeScript — 2025北京西城区小升初志愿填报辅助系统 - 智能推荐、风险校验、历年数据参考
419. [121az/henan-gaokao-lines](https://github.com/121az/henan-gaokao-lines) · ★0 · HTML — 河南高考历年录取分数线查询（省控线 2016-2026 + 高校录取线）
420. [13808796047/gkcx](https://github.com/13808796047/gkcx) · ★0 · PHP — 高校报考志愿查询
421. [1492422609/wuhu](https://github.com/1492422609/wuhu) · ★0 · — — 高考志愿填报
422. [15591683182/gaokao](https://github.com/15591683182/gaokao) · ★0 · HTML — 越进的高考志愿助手 - 位次法智能匹配，冲刺/稳妥/保底一键分类
423. [17602937887/college-entrance-examination-volunteer-consultation](https://github.com/17602937887/college-entrance-examination-volunteer-consultation) · ★0 · Java — 高考志愿咨询服务
424. [17777805937a-droid/gaokao-zhiyuan-app](https://github.com/17777805937a-droid/gaokao-zhiyuan-app) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
425. [1917NW/volunteer_consult_assistant](https://github.com/1917NW/volunteer_consult_assistant) · ★0 · HTML — 高考志愿填报顾问智能体
426. [1hzm/gaokaozhiyuan](https://github.com/1hzm/gaokaozhiyuan) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
427. [2263650579-wq/pujiang-admission-query](https://github.com/2263650579-wq/pujiang-admission-query) · ★0 · CSS — 南京工业大学浦江学院 2024—2025 高考录取位次查询平台
428. [2427775883/aRwQQLxGaE](https://github.com/2427775883/aRwQQLxGaE) · ★0 · — — 【Python计算机毕业设计分享】基于Python的高考志愿填报辅助系统，MySQL Python开发 毕业设计 实战项目【附源码、文档报告、代码讲解】
429. [2427775883/hFkLwIAdEW](https://github.com/2427775883/hFkLwIAdEW) · ★0 · — — 【Python计算机毕业设计分享】基于Python的高考分数线爬取分析系统，MySQL Python开发 毕业设计 实战项目【附源码、文档报告、代码讲解】
430. [258866-Ronk/wenjin-ai-admission](https://github.com/258866-Ronk/wenjin-ai-admission) · ★0 · Java — 问津智愿 - AI 高考志愿填报系统（Java 21 / Spring Boot 4.1 / Spring AI 2.0 / 规则+LLM 混合决策）
431. [2864284429-tec/1500](https://github.com/2864284429-tec/1500) · ★0 · HTML — 高考录取查询网站
432. [3429748z6/Juuuusperx](https://github.com/3429748z6/Juuuusperx) · ★0 · — — (APP version)高考志愿辅助填报系统 用户：高考考生（山东、江西、安徽三省，有待补充） 背景：为了更好地服务考生的志愿填报，为考生个性化推荐学校与专业，帮助其快速获得所需要的高校信息，为考生提供报考决策参考，开发此系统Juuuusperx
433. [524633094/-](https://github.com/524633094/-) · ★0 · — — 西北师大高考招生语音自动问答示例1.0
434. [59262/-gaokao-volunteer-direction-skill](https://github.com/59262/-gaokao-volunteer-direction-skill) · ★0 · — — 面向大模型/Agent 的高考志愿填报方向分析 Skill，包含信息采集、决策框架、风险提示与官方核验流程。
435. [595489145/VolunteerCrawler](https://github.com/595489145/VolunteerCrawler) · ★0 · Python — 高考报志愿爬虫
436. [657175129/gaokaozhiyuan](https://github.com/657175129/gaokaozhiyuan) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
437. [763606865/gaokaozhiyuan](https://github.com/763606865/gaokaozhiyuan) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
438. [7nicetoseeu/gaokaoAIzhiyuan](https://github.com/7nicetoseeu/gaokaoAIzhiyuan) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
439. [97shaoying/gaokao](https://github.com/97shaoying/gaokao) · ★0 · — — 高考志愿填报院校专业查询
440. [99mfz6bcv5-jpg/gaokao-helper](https://github.com/99mfz6bcv5-jpg/gaokao-helper) · ★0 · — — 高考志愿填报助手 - AI智能分析冲稳保专院校推荐
441. [a128zs-svg/baokaotong](https://github.com/a128zs-svg/baokaotong) · ★0 · HTML — “豹考通”软件是一款面向全国高考学子和各高等院校教师的软件
442. [A13788899580/gaokaotianbao](https://github.com/A13788899580/gaokaotianbao) · ★0 · HTML — 福建美术艺考志愿填报助手
443. [a535773929/passion_gaokao_background](https://github.com/a535773929/passion_gaokao_background) · ★0 · Java — 高考志愿后台系统
444. [abaic2/shanxi-gaokao-demo](https://github.com/abaic2/shanxi-gaokao-demo) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
445. [abbd12/gaokao](https://github.com/abbd12/gaokao) · ★0 · — — 高考志愿填报
446. [ACGzhanshi/gaokao_zhiyuan](https://github.com/ACGzhanshi/gaokao_zhiyuan) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
447. [aidless/life-planner](https://github.com/aidless/life-planner) · ★0 · HTML — AI 驱动的人生规划助手（FastAPI + React 18 + Claude API 可选）：学习/考试/高考志愿/职业等 21 个功能模块，Docker Compose 一键启动。
448. [AILateststudio/ailatest-major](https://github.com/AILateststudio/ailatest-major) · ★0 · — — AILatest Major (知途) · 800+ University Majors Encyclopedia & Career Topology — College syllabi, prerequisite course graphs…
449. [airen3339/gaokao-advisor](https://github.com/airen3339/gaokao-advisor) · ★0 · — — 2950 所高校、46 万条分数记录，三档院校智能推荐，Web + uni-app 双端， 在线访问 。
450. [aiyihua2026-sudo/gaokao-ai-admission-agent](https://github.com/aiyihua2026-sudo/gaokao-ai-admission-agent) · ★0 · TypeScript — Open-source Gaokao AI admission planning agent demo with report generation and admin ops dashboard.
451. [alex43211/Gaokao](https://github.com/alex43211/Gaokao) · ★0 · HTML — 恩卓智选 · AI高考志愿开源决策系统。基于大模型与透明算法，提供位次换算、目标倒推、专业AI风险评估及可解释报告。打破信息壁垒，让每个家庭都能获得专家级填报方案。代码开源，逻辑可审，信任可见。
452. [Alexander-Pang5506/gaokao-volunteer](https://github.com/Alexander-Pang5506/gaokao-volunteer) · ★0 · HTML — 高考志愿智能填报系统
453. [alexxx798/gaokao-plan](https://github.com/alexxx798/gaokao-plan) · ★0 · HTML — 高中生学习计划
454. [Alleyoops/consultant](https://github.com/Alleyoops/consultant) · ★0 · HTML — ai高考志愿咨询顾问系统 l4j rag function-calling
455. [allinnb/nb-zhongkao-recommender](https://github.com/allinnb/nb-zhongkao-recommender) · ★0 · TypeScript — 宁波城区中考志愿推荐系统 - 基于冲稳保策略的科学志愿填报工具
456. [Ameki0410/zhiyuan-gpt-college-volunteer](https://github.com/Ameki0410/zhiyuan-gpt-college-volunteer) · ★0 · HTML — 高考志愿填报：志愿方案生成 + 专业顾问 AI 问答（FastAPI + DeepSeek LLM + 专业知识库 RAG + 登录系统）
457. [amosliuster163/qicheng-miniprogram](https://github.com/amosliuster163/qicheng-miniprogram) · ★0 · JavaScript — 启程小程序 - 高考志愿填报问答系统
458. [andyabubu/shenzhen-zhongkao](https://github.com/andyabubu/shenzhen-zhongkao) · ★0 · — — 深圳中考志愿填报参考工具 - Claude Code Skill | AI-powered Shenzhen high school entrance exam volunteer guide
459. [andzero3/gaokaozhiyuantianbao](https://github.com/andzero3/gaokaozhiyuantianbao) · ★0 · Python — 11111
460. [Anirniqs1/gaokao-plan](https://github.com/Anirniqs1/gaokao-plan) · ★0 · HTML — 高考冲刺计划 PWA 静动网页
461. [Anson-an-liu/Gaokao](https://github.com/Anson-an-liu/Gaokao) · ★0 · HTML — 高考志愿填报系统
462. [aoocar/gaokao-volunteer-system](https://github.com/aoocar/gaokao-volunteer-system) · ★0 · — — 基于SpringBoot的高考志愿填报推荐系统
463. [archerda/gkcx](https://github.com/archerda/gkcx) · ★0 · Python — 高考录取批量查询软件~(^_^)
464. [Atlas13-yx/mengzhiyuan-nmg](https://github.com/Atlas13-yx/mengzhiyuan-nmg) · ★0 · HTML — 蒙志愿｜面向内蒙古考生与家长的高考志愿智能决策平台
465. [AustynDing/GoSchool](https://github.com/AustynDing/GoSchool) · ★0 · TypeScript — 2023年人机交互大作业 - 高考志愿填报服务平台
466. [baixinyu2005/gaokao-volunteer-assistant](https://github.com/baixinyu2005/gaokao-volunteer-assistant) · ★0 · JavaScript — 高考志愿智能填报助手：66,990 条真实录取数据 + 冲稳保志愿生成
467. [bamboo-del/gaokao-volunteer-risk-agent](https://github.com/bamboo-del/gaokao-volunteer-risk-agent) · ★0 · Python — 本地运行的高考志愿风险决策系统：档案、咨询、推荐、核验与 PDF 报告
468. [bankpan/wenluqu](https://github.com/bankpan/wenluqu) · ★0 · Python — 由图片计算稳录取分数线
469. [barrrry0718/gaokao-mentor-chat](https://github.com/barrrry0718/gaokao-mentor-chat) · ★0 · HTML — 高考志愿填报AI助手 - 基于张雪峰思维框架的独立聊天应用
470. [bettermen/gaokao-volunteer](https://github.com/bettermen/gaokao-volunteer) · ★0 · Python — 高考志愿填报AI助手 - WorkBuddy Skill。基于位次法和线差法，提供分数匹配、院校推荐、冲稳保方案生成。覆盖全国31省。
471. [bishebao/CollegeEntranceExamApplicationAssistanceSystem](https://github.com/bishebao/CollegeEntranceExamApplicationAssistanceSystem) · ★0 · — — 基于SSM的高考志愿辅助填报系统
472. [bishebao/CollegeEntranceExamApplicationAssistanceSystem02](https://github.com/bishebao/CollegeEntranceExamApplicationAssistanceSystem02) · ★0 · — — 基于SSM的高考志愿辅助填报系统
473. [bishebao/CollegeEntranceExamApplicationAssistanceSystem03](https://github.com/bishebao/CollegeEntranceExamApplicationAssistanceSystem03) · ★0 · — — 基于SSM的高考志愿辅助填报系统
474. [bishebao/CollegeEntranceExamApplicationAssistanceSystem05](https://github.com/bishebao/CollegeEntranceExamApplicationAssistanceSystem05) · ★0 · — — 基于SSM的高考志愿辅助填报系统
475. [bishebao/CollegeEntranceExamMajorSelectionAssistanceSystem](https://github.com/bishebao/CollegeEntranceExamMajorSelectionAssistanceSystem) · ★0 · — — 基于SSM的高考志愿选择辅助系统
476. [bishebao/Fruitsupermarketsystem](https://github.com/bishebao/Fruitsupermarketsystem) · ★0 · — — 基于SpringBoot Vue研究生志愿填报辅助系统
477. [bishebao/Postgraduatevoluntaryapplicationassistancesystem](https://github.com/bishebao/Postgraduatevoluntaryapplicationassistancesystem) · ★0 · — — 基于SpringBoot Vue研究生志愿填报辅助系统
478. [bitcoin2000/gaokao-agent](https://github.com/bitcoin2000/gaokao-agent) · ★0 · HTML — 四川高考志愿Agent - 基于四川省教育考试院2024年官方数据
479. [Black-Dragon456/admission-auto](https://github.com/Black-Dragon456/admission-auto) · ★0 · Python — 江西2026高考录取自动化配置，v1是浏览器自动获取，v2是接口获取，配置准考证号和身份证号在config.ini更改就行
480. [blinknote/lidelinghang](https://github.com/blinknote/lidelinghang) · ★0 · — — 2026 全国 29 省新高考选科与志愿填报模式速查总表、高校体检限报专业清单（色弱/色盲/视力/身高）及高考志愿规划师排表防错手册（含 JSON/CSV 数据）
481. [bobisun8-ops/hubei-gaokao-volunteer](https://github.com/bobisun8-ops/hubei-gaokao-volunteer) · ★0 · HTML — 湖北（武汉）高考志愿填报工作台：院校专业组投档线 2024-2026、冲稳保分档、线差法/位次法换算、45×6 志愿表导出与平行志愿模拟投档
482. [BoilTask/henan-gaokao-zhiyuan](https://github.com/BoilTask/henan-gaokao-zhiyuan) · ★0 · HTML — 河南高考志愿填报系统，方便进行编辑和导出
483. [boobduck/final_project](https://github.com/boobduck/final_project) · ★0 · — — 备有录取分数线查询
484. [botonwa83-byte/gaokao-data](https://github.com/botonwa83-byte/gaokao-data) · ★0 · — — 高考数据集副本（供志愿通管道自动拉取）
485. [botonwa83-byte/zhiyuantong](https://github.com/botonwa83-byte/zhiyuantong) · ★0 · Swift — 高考志愿填报神器
486. [BugCreateMachine/zhixuan-weilai](https://github.com/BugCreateMachine/zhixuan-weilai) · ★0 · JavaScript — 智选未来 — 高考专业推荐系统
487. [bugkiwi/path-to-tsinghua](https://github.com/bugkiwi/path-to-tsinghua) · ★0 · JavaScript — 我的清华大学学习路径 - 从小学1年级到高考的132个月计划
488. [Business-Unit-for-Gaokao/zhangshanggaokao](https://github.com/Business-Unit-for-Gaokao/zhangshanggaokao) · ★0 · Python — Gaokao crawler factory and admission-plans collector
489. [BYF158/xgk](https://github.com/BYF158/xgk) · ★0 · — — 阿尔法公司的高考志愿推荐系统
490. [BYnanmeng/gaokaoRecommend](https://github.com/BYnanmeng/gaokaoRecommend) · ★0 · — — 基于协同过滤和内容的高校报考推荐管理系统
491. [bysj2022NB/gaokao_multi_agent_deepseek_spider_llm_rec2027](https://github.com/bysj2022NB/gaokao_multi_agent_deepseek_spider_llm_rec2027) · ★0 · Python — 【夯爆了！多智能体大模型毕业设计】LangGraph+多Agent协作编排的高考志愿填报推荐系统(爬虫+大屏可视化+志愿填报助手+智能推荐)-计算机毕业设计
492. [bysj2022NB/python25_pyspark_gaokao_rec](https://github.com/bysj2022NB/python25_pyspark_gaokao_rec) · ★0 · Python — 计算机毕业设计PySpark+大模型高考推荐系统 高考分数线预测 高考爬虫 协同过滤推荐算法 Vue.js Django Hadoop 大数据毕设
493. [byteuser1977/gaokao-volunteer](https://github.com/byteuser1977/gaokao-volunteer) · ★0 · Python — 基于北京2026年招生数据的AI辅助志愿填报工具
494. [ByteZen-Code/gaokao-advisor-skill](https://github.com/ByteZen-Code/gaokao-advisor-skill) · ★0 · — — 高考报考skill
495. [Calvingen3/gaokao-volunteer-advisor](https://github.com/Calvingen3/gaokao-volunteer-advisor) · ★0 · HTML — 高考志愿深度咨询工作流：方法、问卷与报告模板（脱敏，无真实考生信息）· Gaokao volunteer advisory workflow: methodology, questionnaire & report templates (anonymized)
496. [CARROTLIKE/springboot_admission_promotion_volunteer_service_smart_community_elderly_health](https://github.com/CARROTLIKE/springboot_admission_promotion_volunteer_service_smart_community_elderly_health) · ★0 · — — 招生宣传管理系统专注于高校招生宣传，提供招生信息发布、宣传活动管理、报名咨询、数据统计分析等功能，帮助学校优化招生宣传策略，提升生源质量和招生效率；志愿服务管理系统致力于志愿者组织与服务管理，支持志愿活动发布、志愿者报名、服务时长统计、考核评价等功能…
497. [casesic/college-application-preference](https://github.com/casesic/college-application-preference) · ★0 · TypeScript — 高考志愿排序器，我发现用excel或者其他文件换志愿顺序太麻烦了，就写了这个小工具
498. [cc583/shanxi-gaokao-helper](https://github.com/cc583/shanxi-gaokao-helper) · ★0 · JavaScript — 高考志愿填报
499. [CEES607/volunteer-recommendation](https://github.com/CEES607/volunteer-recommendation) · ★0 · JavaScript — 给高考生推荐志愿
500. [CF1928/collage_admition_app](https://github.com/CF1928/collage_admition_app) · ★0 · TypeScript — 明策·可信志愿填报顾问：输入成绩/省份/选科与兴趣偏好，输出冲稳保分层志愿方案的高考志愿填报辅助应用
501. [chaojihaohaoxia-spec/gaokao-2026-engineering-report](https://github.com/chaojihaohaoxia-spec/gaokao-2026-engineering-report) · ★0 · HTML — 重庆2026物理类586分工科志愿复核报告
502. [chaojihaohaoxia-spec/gaokao-publish](https://github.com/chaojihaohaoxia-spec/gaokao-publish) · ★0 · HTML — Static gaokao admissions report
503. [ChaoYu-ChinaSZ/gaokao-mentor](https://github.com/ChaoYu-ChinaSZ/gaokao-mentor) · ★0 · Python — 高考志愿Mentor系统 - AI驱动的自我认知与专业选择对话引擎，基于Ikigai+RIASEC+现实约束三维评估框架
504. [Chen-3-W/gaokao-form](https://github.com/Chen-3-W/gaokao-form) · ★0 · HTML — 高考志愿·考生资料收集
505. [chengming11100614-tech/zhiyuan-major-guide](https://github.com/chengming11100614-tech/zhiyuan-major-guide) · ★0 · Python — 高考志愿专业选择工具与专业知识书
506. [chenwu900/-](https://github.com/chenwu900/-) · ★0 · — — 中考志愿填报模拟
507. [chushang2016/11844](https://github.com/chushang2016/11844) · ★0 · — — 高考志愿辅助填报
508. [chushang2016/11845](https://github.com/chushang2016/11845) · ★0 · — — 高考志愿选择辅助
509. [chushang2016/11957](https://github.com/chushang2016/11957) · ★0 · — — 高考志愿智能推荐
510. [chushang2016/12033](https://github.com/chushang2016/12033) · ★0 · — — 融合多源高校画像数据与协同过滤算法的高考择校推荐系统
511. [cityisempty/liaoninggaokao](https://github.com/cityisempty/liaoninggaokao) · ★0 · JavaScript — 辽宁高考录取最低分查询工具
512. [clang3722/gx-gaokao-volunteer](https://github.com/clang3722/gx-gaokao-volunteer) · ★0 · JavaScript — 广西高考志愿填报模拟平台 - LanMay Studio · 岚芒工作室 · clang
513. [Clemence-jzq/GaoKao](https://github.com/Clemence-jzq/GaoKao) · ★0 · PHP — 志在帮助填写高考志愿
514. [CMDLT/gaokao](https://github.com/CMDLT/gaokao) · ★0 · Python — 志愿推荐
515. [cml19891124/HuiZe](https://github.com/cml19891124/HuiZe) · ★0 · Objective-C — 志愿填报app
516. [congkaili0123-slience/admission-policy-matcher](https://github.com/congkaili0123-slience/admission-policy-matcher) · ★0 · — — 基于用户画像的升学政策智能匹配系统（广东高考·B 端机构工具）：产品定义、UI 架构与端到端 Demo。团队项目，本仓库只收录本人负责的产品设计与演示部分。
517. [congyuemao/claude-opus-5.5-exam](https://github.com/congyuemao/claude-opus-5.5-exam) · ★0 · TeX — 2026 年普通高等学校招生全国统一考试 · 外语（Claude 语）：照着高考新课标Ⅰ卷排版的冷面讽刺试卷，致敬 gpt-6.2-exam
518. [CrazyHuiLiang/zy](https://github.com/CrazyHuiLiang/zy) · ★0 · JavaScript — 协助弟弟填报高考志愿
519. [crisw2008/beijing-gaokao-3500](https://github.com/crisw2008/beijing-gaokao-3500) · ★0 · TypeScript — 高考英语、CET-4 与日语 N5–N4 私人背词网站：每日计划、间隔复习、错词、统计、发布考试与 GitHub 私有存档。
520. [cry42512162/gaokao](https://github.com/cry42512162/gaokao) · ★0 · Makefile — 帮助高考志愿规划师高效分析院校录取数据 —— 院校查询、多校对比、位次换算、智能推荐、报告生成。
521. [csr2020/gaokao-volunteer](https://github.com/csr2020/gaokao-volunteer) · ★0 · Python — 高考志愿推荐模拟系统
522. [cufelouis/Python3-](https://github.com/cufelouis/Python3-) · ★0 · — — 由于我们的acm的指导老师对项目组布置的一个高考志愿，学校推荐，是大数据和机器学习的结合，我负责的是爬取数据，给机器学习小组用，我想说的是这是我爬过除反爬以外最恶心的数据，因为数据不在你搜索当前学校网页上看到的那样，是通过js生成的。数据来源：…
523. [daffy142434/gaokao-2026](https://github.com/daffy142434/gaokao-2026) · ★0 · JavaScript — 雪峰AI高考志愿填报助手 - Vue3 + Express + DeepSeek
524. [Damonhhh/gaokao-advisor-open](https://github.com/Damonhhh/gaokao-advisor-open) · ★0 · JavaScript — 开源高考志愿 AI 参考工具包，内置 2024-2025 投档参考数据与 Vercel/Node API。
525. [dhammanaga/shanghai-gaokao-map](https://github.com/dhammanaga/shanghai-gaokao-map) · ★0 · CSS — Interactive Shanghai gaokao and art-admission score mapper
526. [dicksonzhou/-](https://github.com/dicksonzhou/-) · ★0 · TypeScript — 高考志愿填报助手
527. [dicsonpan/xingtu](https://github.com/dicsonpan/xingtu) · ★0 · TypeScript — 星途 - 中考偏科生职教志愿填报助手 | TRAE AI创造力大赛社会服务赛道
528. [Ding-6/gaokao-app](https://github.com/Ding-6/gaokao-app) · ★0 · JavaScript — 河北高考志愿模拟填报系统：位次换算、冲稳保排序、志愿管理与 Excel/PDF 导出（Flask + SQLite + 原生 JS）
529. [diyaluo/gaokao-advisor](https://github.com/diyaluo/gaokao-advisor) · ★0 · HTML — 高考志愿智能评估 - AI帮你选大学选专业
530. [diyiwuyan/gaokao-agent](https://github.com/diyiwuyan/gaokao-agent) · ★0 · Python — 高考志愿填报 AI Agent - 基于 LangGraph ReAct 架构的智能填报助手
531. [DNSPre/wps-gaokao-system](https://github.com/DNSPre/wps-gaokao-system) · ★0 · TypeScript — WPS 高考志愿填报系统 - AI 驱动的产品开发工作流成果
532. [DoD-JY/gk-helper](https://github.com/DoD-JY/gk-helper) · ★0 · TypeScript — 高考志愿填报助手
533. [donghongyu68612/henan-art-volunteer](https://github.com/donghongyu68612/henan-art-volunteer) · ★0 · HTML — 河南艺术生高考志愿填报助手
534. [DongZHI601/zj-gaokao-analyzer](https://github.com/DongZHI601/zj-gaokao-analyzer) · ★0 · — — 浙江高考志愿分析系统
535. [Doting-du/cn-grad-admission-collector](https://github.com/Doting-du/cn-grad-admission-collector) · ★0 · Python — WorkBuddy 技能：逐条回溯高校官方原文采集考研招生计划，输出可筛选 Excel 与采集报告
536. [duduge1/gaokaozhiyuantianbao](https://github.com/duduge1/gaokaozhiyuantianbao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
537. [dundunge/-2026-jiangsu-gaokao](https://github.com/dundunge/-2026-jiangsu-gaokao) · ★0 · Python — 江苏高考志愿推荐系统 · 按分数/位次/层次/地区/学费筛选院校专业组并自动冲稳保（开源代码骨架，不含完整爬取数据）
538. [echo567jxnk/ai-zhiyuan-workbench](https://github.com/echo567jxnk/ai-zhiyuan-workbench) · ★0 · HTML — 面向高考志愿填报新手的 AI 辅助流程工作台
539. [EdisonFan/gk-collect](https://github.com/EdisonFan/gk-collect) · ★0 · Python — gaokao admission data collector
540. [eggeggeggegg/scrapy_gaokao](https://github.com/eggeggeggegg/scrapy_gaokao) · ★0 · — — 利用python scrapy框架爬取中国高考志愿网相关信息
541. [Ekonoio/gaokao-zhiyuan-zhejiang-skill](https://github.com/Ekonoio/gaokao-zhiyuan-zhejiang-skill) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
542. [emberuh/Code-bijherwjes-Java](https://github.com/emberuh/Code-bijherwjes-Java) · ★0 · Java — 【计算机毕业设计_软赛】基于SpringBoot+Vue的融合多源高校画像数据与协同过滤算法的高考择校推荐系统【毕业设计源码 毕业设计论文 毕业设计完整项目 可运行 二次开发 前后端 毕业设计、本科毕业设计、毕业设计源码、毕业设计论文、java 毕业设计…
543. [emberuh/Code-btxwkqehdo-Java](https://github.com/emberuh/Code-btxwkqehdo-Java) · ★0 · Java — 【计算机毕业设计_软赛】基于SpringBoot+Vue的大学志愿填报系统【毕业设计源码 毕业设计论文 毕业设计完整项目 可运行 二次开发 前后端 毕业设计、本科毕业设计、毕业设计源码、毕业设计论文、java 毕业设计、springboot 毕业设计…
544. [emberuh/Code-gixreuivkj-Java](https://github.com/emberuh/Code-gixreuivkj-Java) · ★0 · Java — 【计算机毕业设计_软赛】基于SpringBoot+Vue的springboot + 爬虫 高考志愿智能推荐系统(论文+PPT)【毕业设计源码 毕业设计论文 毕业设计完整项目 可运行 二次开发 前后端 毕业设计、本科毕业设计、毕业设计源码、毕业设计论文…
545. [emberuh/Code-lhvisbdopi-Java](https://github.com/emberuh/Code-lhvisbdopi-Java) · ★0 · Java — 【计算机毕业设计_软赛】基于SpringBoot+Vue的高考志愿智能推荐系统【毕业设计源码 毕业设计论文 毕业设计完整项目 可运行 二次开发 前后端 毕业设计、本科毕业设计、毕业设计源码、毕业设计论文、java 毕业设计、springboot 毕业设计…
546. [Erdensn/-](https://github.com/Erdensn/-) · ★0 · — — Gaokao Prep Hub - 一站式高考学习中心 这是一个专注于帮助中国高中生系统化备考高考的静态网站。网站旨在提供一个简洁、高效、无干扰的自主学习环境，将所有关键备考工具整合在一个页面中。 ✨ 核心功能…
547. [ethangarcia692/26bishe-2654-ji-yu-docker-de-gao-kao-zhi-yuan-tui-jian-xi](https://github.com/ethangarcia692/26bishe-2654-ji-yu-docker-de-gao-kao-zhi-yuan-tui-jian-xi) · ★0 · — — 基于docker的高考志愿推荐系统
548. [EvanGot/college-recommendation](https://github.com/EvanGot/college-recommendation) · ★0 · Vue — 高考志愿填报推荐系统
549. [ExcellentYoung/System-for-GaoKao](https://github.com/ExcellentYoung/System-for-GaoKao) · ★0 · — — C#+AE开发，包括基本地图操作、查询、志愿填报意见、渲染、制图、密度分析、网络分析、图表分析等。
550. [fang937/system](https://github.com/fang937/system) · ★0 · Java — 这个是适用于河北师范大学的一个平时作业的基础志愿填报系统
551. [fanko1217/gaokao-star-map](https://github.com/fanko1217/gaokao-star-map) · ★0 · HTML — 高考志愿星图·河南物理类2026 一句话生成的单文件填报地图
552. [fbdgfn/zhangxuefengskill](https://github.com/fbdgfn/zhangxuefengskill) · ★0 · — — 基于张雪峰全部公开言论深度调研，整合5个心智模型、8条决策启发式和完整表达DNA，内置17个知识库模块、792个本科专业就业数据、2600+高校信息。核心定位：高考志愿填报实战咨询。覆盖选专业、选学校、选城市、新高考选科、冲稳保策略、八连问筛选法…
553. [fdj1971/baokao-xunkua](https://github.com/fdj1971/baokao-xunkua) · ★0 · — — 赢鼎高考报考快讯：报考快讯、院校资讯、选科数据、讲课素材
554. [Fede-V8/fujian-gaokao-converter](https://github.com/Fede-V8/fujian-gaokao-converter) · ★0 · Python — 福建物理类模考→高考换算器：位次比例 + 市上线率口径 + 三年院校专业组投档线推荐，纯静态网页零构建
555. [FEI-SHEN123/ZhangXuefeng-Style-Gaokao-Voice-Agent](https://github.com/FEI-SHEN123/ZhangXuefeng-Style-Gaokao-Voice-Agent) · ★0 · Python — 张雪峰风格高考志愿语音 Agent：支持语音输入、Qwen 推理、阿里百炼语音合成与自定义音色。
556. [feifeigongzhu123/zhiyuanbao](https://github.com/feifeigongzhu123/zhiyuanbao) · ★0 · HTML — 辽宁高考志愿参考（纯静态）
557. [fengchunlong/gaokao](https://github.com/fengchunlong/gaokao) · ★0 · CSS — 使用flask + requests 实现吉林省2018高考成绩和录取查询功能
558. [Fengjh-cs/gaokao-volunteer](https://github.com/Fengjh-cs/gaokao-volunteer) · ★0 · Java — 高考志愿智能推荐与数据分析平台 | React + Spring Boot + MySQL + Redis
559. [fengshaobovip-creator/gaokao-web](https://github.com/fengshaobovip-creator/gaokao-web) · ★0 · JavaScript — 奶茶高考 · 河南高考志愿院校数据库。951所公办本科院校，含985/211/双一流层次、城市、专业设置、保研率与河南录取位次，支持多维筛选与冲稳保定位。
560. [FISH-IS-KING/Gaokao-Score-Technical-Analysis](https://github.com/FISH-IS-KING/Gaokao-Score-Technical-Analysis) · ★0 · — — 运用 SMA、布林带、RSI 等金融技术指标对高考录取分数线进行趋势分析与超买超卖判断，实现娱乐性分数预测。
561. [FiveFingersMountain/for-xuan](https://github.com/FiveFingersMountain/for-xuan) · ★0 · JavaScript — 高三数学错题强化营（诊断 + 2025 新高考Ⅱ卷真题练习 + 复习计划）
562. [fourkingsorg/College-Entrance-Backgroud](https://github.com/fourkingsorg/College-Entrance-Backgroud) · ★0 · — — 高考志愿项目仓库
563. [fourkingsorg/College-Entrance-Foreground](https://github.com/fourkingsorg/College-Entrance-Foreground) · ★0 · — — 高考志愿项目前端开发
564. [freemedom/shandong_gaokao_toudang](https://github.com/freemedom/shandong_gaokao_toudang) · ★0 · Python — 山东省2022年普通类常规批第一次志愿投档情况表
565. [Fuchenchenle/gaokaodemo](https://github.com/Fuchenchenle/gaokaodemo) · ★0 · — — 高考模拟填报
566. [fulvicin-01/anhui-gaokao-2025-985-211](https://github.com/fulvicin-01/anhui-gaokao-2025-985-211) · ★0 · HTML — 2025年全国985/211高校安徽物理类录取分数线及位次查询（含离线HTML与Android APK）
567. [gaishixiaozhu/-](https://github.com/gaishixiaozhu/-) · ★0 · HTML — 蜻蜓志愿填报查询助手
568. [ganlanshu/zhiyuan](https://github.com/ganlanshu/zhiyuan) · ★0 · — — 如何填报志愿以及填报过程中产生的数据，用来记录版本
569. [GaoKaoScore/gaokaoscore.github.io](https://github.com/GaoKaoScore/gaokaoscore.github.io) · ★0 · HTML — 高考志愿参考
570. [gbwxy/Gaokao-Assistant](https://github.com/gbwxy/Gaokao-Assistant) · ★0 · HTML — 高考志愿填报AI助手
571. [gehaibo/gaokao](https://github.com/gehaibo/gaokao) · ★0 · CSS — 简单的高考志愿选报助手
572. [gelun/gaokao2015](https://github.com/gelun/gaokao2015) · ★0 · C# — 高考报考2015版本
573. [Gesrua/zhejiang-gaokao-application-selector](https://github.com/Gesrua/zhejiang-gaokao-application-selector) · ★0 · HTML — 浙江高考志愿快速筛选
574. [ghoulvspol/gaokao](https://github.com/ghoulvspol/gaokao) · ★0 · JavaScript — 2026 高考选专业与志愿策略网站
575. [goetheyh/gk](https://github.com/goetheyh/gk) · ★0 · Python — 基于多源数据融合与AI的高考志愿辅助可视化系统
576. [gouzi77/gaokao-volunteer](https://github.com/gouzi77/gaokao-volunteer) · ★0 · JavaScript — 高考志愿填报助手 - AI智能志愿推荐系统
577. [GraceGu1012/zhiyuan](https://github.com/GraceGu1012/zhiyuan) · ★0 · Python — 高考志愿填报
578. [GraduationProject-ssm/10900ssm](https://github.com/GraduationProject-ssm/10900ssm) · ★0 · Java — 10900ssm高考志愿选择辅助系统
579. [griffithsyk/gaokaozhuanye](https://github.com/griffithsyk/gaokaozhuanye) · ★0 · Vue — 上海高考模拟志愿填报系统
580. [gritechomepm-art/zhiyuantong](https://github.com/gritechomepm-art/zhiyuantong) · ★0 · HTML — 高考志愿通网站
581. [Group-Course-Project/keshe](https://github.com/Group-Course-Project/keshe) · ★0 · HTML — 这是关于中考志愿填报的课设仓库
582. [gugu-gaga36/ai-gaokao-consult-exam](https://github.com/gugu-gaga36/ai-gaokao-consult-exam) · ★0 · TypeScript — AI 高考志愿填报模拟咨询考核系统：兼容 OpenAI 多模型、家长人设防跳戏演练、知识库双侧隔离引用与独立 AI 考官可视化复盘
583. [guihuaju/gao-kao](https://github.com/guihuaju/gao-kao) · ★0 · — — 高考志愿系统
584. [guohuiyuan/ky-score-system](https://github.com/guohuiyuan/ky-score-system) · ★0 · Go Template — 基于 Go 语言和动态配置构建的高性能、极简、开箱即用的考研估分与志愿填报辅助系统。
585. [guoyucheng/viper](https://github.com/guoyucheng/viper) · ★0 · — — 高考志愿查询
586. [guthg/gaokao-spider](https://github.com/guthg/gaokao-spider) · ★0 · Python — 爬取每个省份的大学录取最低分数和最低排名
587. [gxh665528-web/xiangyang-zhiyuan](https://github.com/gxh665528-web/xiangyang-zhiyuan) · ★0 · TypeScript — 向阳志愿｜高考志愿探索原型，以合成数据演示偏好筛选、候选比较和方案整理。React · NestJS · Python
588. [GZgreywolfy/gaokao-volunteer-assistant](https://github.com/GZgreywolfy/gaokao-volunteer-assistant) · ★0 · — — 高考志愿填报助手 - AI Agent Skill，帮助考生根据分数、位次、省份等信息提供院校与专业填报建议
589. [H1009970340-lgtm/bupt-admissions-website](https://github.com/H1009970340-lgtm/bupt-admissions-website) · ★0 · — — 北京邮电大学 2026 本科招生信息平台：招生计划、历年分数、学费资助、录取规则、就业去向等信息展示，含静态招生页与全栈数据驱动版本。
590. [haixiclh/666666-](https://github.com/haixiclh/666666-) · ★0 · — — 一个分享高考志愿的网站
591. [HAJIMI-AI/HAJIMI_GK](https://github.com/HAJIMI-AI/HAJIMI_GK) · ★0 · TypeScript — 高考志愿助手
592. [Hammer8848/gaokao-application-advisor](https://github.com/Hammer8848/gaokao-application-advisor) · ★0 · — — Codex skill for China Gaokao application planning with school-major recommendations, admission risk, salary outlook, and career…
593. [hanabi7/gaokao_volunteer_restart](https://github.com/hanabi7/gaokao_volunteer_restart) · ★0 · Python — 高考志愿AI助手 - 重构版
594. [happyli1984/gaokao-consulting-industry-analysis](https://github.com/happyli1984/gaokao-consulting-industry-analysis) · ★0 · — — 中国高考志愿填报咨询行业深度分析报告 - 2026
595. [Happytt23333/GaoKaoZhi](https://github.com/Happytt23333/GaoKaoZhi) · ★0 · Java — An application for GaoKao Zhiyuan
596. [hbluta71988/Juuuusperx](https://github.com/hbluta71988/Juuuusperx) · ★0 · — — (APP version)高考志愿辅助填报系统 用户：高考考生（山东、江西、安徽三省，有待补充） 背景：为了更好地服务考生的志愿填报，为考生个性化推荐学校与专业，帮助其快速获得所需要的高校信息，为考生提供报考决策参考，开发此系统
597. [Healeryou/AIChat](https://github.com/Healeryou/AIChat) · ★0 · — — 高考填报志愿AI问答助手
598. [henry2026a/bishe-Java-springboot-SSM-vue-js-uniapp-1788524985](https://github.com/henry2026a/bishe-Java-springboot-SSM-vue-js-uniapp-1788524985) · ★0 · — — 【毕设分享】基于Java的springboot_SSM+vue.js+uniapp小程序的基于数据挖掘的高考志愿推荐系统附带文章源码部署视频讲解等.md
599. [henry2026a/bishe-Java-springboot-SSM-vue-js-uniapp-1788534050](https://github.com/henry2026a/bishe-Java-springboot-SSM-vue-js-uniapp-1788534050) · ★0 · — — 【毕设分享】基于Java的springboot_SSM+vue.js+uniapp小程序的平行志愿填报系统附带文章源码部署视频讲解等.md
600. [henry2026a/bishe-Java-springboot-SSM-vue-js-uniapp-1788558138](https://github.com/henry2026a/bishe-Java-springboot-SSM-vue-js-uniapp-1788558138) · ★0 · — — 【毕设分享】基于Java的springboot_SSM+vue.js+uniapp小程序的融合多源高校画像数据与协同过滤算法的高考择校推荐系统附带文章源码部署视频讲解等.md
601. [henry2026a/bishe-Java-springboot-SSM-vue-js-uniapp-1788565837](https://github.com/henry2026a/bishe-Java-springboot-SSM-vue-js-uniapp-1788565837) · ★0 · — — 【毕设分享】基于Java的springboot_SSM+vue.js+uniapp小程序的高考志愿咨询平台附带文章源码部署视频讲解等.md
602. [henry2026a/bishe-Java-springboot-SSM-vue-js-uniapp-1788565915](https://github.com/henry2026a/bishe-Java-springboot-SSM-vue-js-uniapp-1788565915) · ★0 · — — 【毕设分享】基于Java的springboot_SSM+vue.js+uniapp小程序的高考志愿智能推荐系统附带文章源码部署视频讲解等.md
603. [henry2026a/bishe-Java-springboot-SSM-vue-js-uniapp-20260903-182658-1788565876](https://github.com/henry2026a/bishe-Java-springboot-SSM-vue-js-uniapp-20260903-182658-1788565876) · ★0 · — — 【毕设分享】基于Java的springboot_SSM+vue.js+uniapp小程序的高考志愿咨询平台附带文章源码部署视频讲解等_20260903_182658.md
604. [henry2026a/bishe-springboot-vue-js-1788674292](https://github.com/henry2026a/bishe-springboot-vue-js-1788674292) · ★0 · — — 【毕设分享】基于springboot+vue.js的平行志愿填报系统附带文章源码部署视频讲解等.md
605. [henry2026a/bishe-springboot-vue-js-1788697298](https://github.com/henry2026a/bishe-springboot-vue-js-1788697298) · ★0 · — — 【毕设分享】基于springboot+vue.js的高考志愿咨询平台附带文章源码部署视频讲解等.md
606. [henry2026a/bishe-springboot-vue-js-uniapp-1788642422](https://github.com/henry2026a/bishe-springboot-vue-js-uniapp-1788642422) · ★0 · — — 【毕设分享】基于springboot+vue.js+uniapp的研究生志愿填报辅助系统附带文章源码部署视频讲解等.md
607. [henry2026a/bishe-springboot-vue-js-uniapp-1788655928](https://github.com/henry2026a/bishe-springboot-vue-js-uniapp-1788655928) · ★0 · — — 【毕设分享】基于springboot+vue.js+uniapp的高考志愿咨询平台附带文章源码部署视频讲解等.md
608. [henry2026a/bishe-springboot-vue-js-uniapp-1788655979](https://github.com/henry2026a/bishe-springboot-vue-js-uniapp-1788655979) · ★0 · — — 【毕设分享】基于springboot+vue.js+uniapp的高考志愿填报自助查询系统附带文章源码部署视频讲解等.md
609. [henry2026a/bishe-springboot-vue-js-uniapp-1788656025](https://github.com/henry2026a/bishe-springboot-vue-js-uniapp-1788656025) · ★0 · — — 【毕设分享】基于springboot+vue.js+uniapp的高考志愿填报辅助系统附带文章源码部署视频讲解等.md
610. [henry2026a/bishe-ssm-vue-js-uniapp-1788735663](https://github.com/henry2026a/bishe-ssm-vue-js-uniapp-1788735663) · ★0 · — — 【毕设分享】基于ssm+vue.js+uniapp小程序的研究生志愿填报辅助系统附带文章和源代码部署视频讲解等.md
611. [henry2026a/bishe-ssm-vue-js-uniapp-1788746648](https://github.com/henry2026a/bishe-ssm-vue-js-uniapp-1788746648) · ★0 · — — 【毕设分享】基于ssm+vue.js+uniapp小程序的高考志愿填报自助查询系统附带文章和源代码部署视频讲解等.md
612. [henry2026a/bishe-ssm-vue-js-uniapp-1788746692](https://github.com/henry2026a/bishe-ssm-vue-js-uniapp-1788746692) · ★0 · — — 【毕设分享】基于ssm+vue.js+uniapp小程序的高考志愿填报辅助系统附带文章和源代码部署视频讲解等.md
613. [henrypp96/gaokao-zhiyuantong](https://github.com/henrypp96/gaokao-zhiyuantong) · ★0 · JavaScript — ?????????????,??????? API ?????????
614. [Heroage-boos/xuefeng-agent](https://github.com/Heroage-boos/xuefeng-agent) · ★0 · Python — 高考志愿分析推荐，基于真实的数据和网站
615. [Hervay-zhang/gaokao-admission-agent](https://github.com/Hervay-zhang/gaokao-admission-agent) · ★0 · Python — 广东新高考志愿填报规划 Agent
616. [hhive/gaokao-zhiyuan-skill](https://github.com/hhive/gaokao-zhiyuan-skill) · ★0 · Python — 用于高考志愿填报参考
617. [histcat/Shandong-Gaokao-Application-Cut-off-Comparison](https://github.com/histcat/Shandong-Gaokao-Application-Cut-off-Comparison) · ★0 · Python — 山东省教育厅通常会在正式录取结果公布前几天发布投档表。你可以参考该表提前查询录取结果。——For Shandong Gaokao: A Python desktop tool that parses the PDF of application…
618. [hj312743-tech/jiangsu-zhuanben-2027](https://github.com/hj312743-tech/jiangsu-zhuanben-2027) · ★0 · JavaScript — 2027 江苏专转本模拟志愿填报 · 小遥学长版
619. [hj312743-tech/sutianjiaoyu-zhiyuan-2027](https://github.com/hj312743-tech/sutianjiaoyu-zhiyuan-2027) · ★0 · JavaScript — 2027 江苏专转本模拟志愿填报 · 苏天教育版
620. [Hjl0529871/cq-zhiyuan](https://github.com/Hjl0529871/cq-zhiyuan) · ★0 · HTML — 重庆新高考志愿辅助系统：位次法预测 + AI 分析 + 96 志愿梯度方案
621. [honestandcurious/Langchain4j](https://github.com/honestandcurious/Langchain4j) · ★0 · HTML — AI志愿填报顾问
622. [hongtu0909/-2026-](https://github.com/hongtu0909/-2026-) · ★0 · — — 贵州省2026年高考的专业计划数详细数据
623. [hswzhigao/gaokao-data-engineering](https://github.com/hswzhigao/gaokao-data-engineering) · ★0 · JavaScript — FDE: 全国高校录取分数采集与可视化 — 从中国教育在线API采集2972所高校×31生源省×2025年录取分数
624. [huihuiy021/gaokaoZhiyuan-privacy](https://github.com/huihuiy021/gaokaoZhiyuan-privacy) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
625. [huwan1564165/GaokaoVolunteerAI](https://github.com/huwan1564165/GaokaoVolunteerAI) · ★0 · Python — 该项目是为高考志愿选择提供AI辅助的工具
626. [hzcf520/xuefeng-agent](https://github.com/hzcf520/xuefeng-agent) · ★0 · HTML — 雪峰Agent - AI高考志愿填报助手 (GitHub Pages版)
627. [ihugang/2024Majors](https://github.com/ihugang/2024Majors) · ★0 · Go — 2024年普通高校招生专业选考科目要求 从网站到excel
628. [iio2m/gaokao-ai-chat](https://github.com/iio2m/gaokao-ai-chat) · ★0 · HTML — 高考志愿AI多角色对话 - 纯角色提示词驱动，无预置数据
629. [iio2m/gaokao-guangxi-2026](https://github.com/iio2m/gaokao-guangxi-2026) · ★0 · HTML — 广西2026高考志愿填报助手 - 基于AI多角色对话的广西物理类高考志愿填报智能工具
630. [ikun5208/gaokao-system](https://github.com/ikun5208/gaokao-system) · ★0 · TypeScript — 高考模拟填报看板
631. [inmis/Ssems](https://github.com/inmis/Ssems) · ★0 · HTML — 《自学考试收费管理系统》是为自学考试收费管理部门专门开发的一套管理系统。包括自学考试和教师资格考试，是一套对基本信息考试类型、电子档案费、考生基本信息、报考信息、年度码、教师资格考试报考录入、花名册、交费通知单、自学考试报考录入、交费通知单…
632. [insensible104/GaokaoAgent](https://github.com/insensible104/GaokaoAgent) · ★0 · Python — Agentic college admission planning and backtesting system.
633. [Irwin-hu/GaoKao_University_inquiry](https://github.com/Irwin-hu/GaoKao_University_inquiry) · ★0 · — — 这是一个针对大类招生的高考学校信息查询工具，包括各省分数线、专业分数线/位次、招生计划、一分一段等信息查询。
634. [itcoderyhl/ncee-help-server](https://github.com/itcoderyhl/ncee-help-server) · ★0 · HTML — 基于SpringBoot+Vue前后端分离的高考志愿填报网，系统包含管理员、院校、学生角色，功能如下： 管理员：首页统计；用户管理；院校管理（院校类型、院校管理）；专业管理（专业门类…
635. [ITenderL/consultant](https://github.com/ITenderL/consultant) · ★0 · Java — AI考生志愿填报助手
636. [itrilogy/LUCY-WENJIN](https://github.com/itrilogy/LUCY-WENJIN) · ★0 · Python — 问津 · WenJin（理数·三思）— 江西新高考 3+1+2 志愿填报助手：院校查询 · 冲稳保推荐 · AI 分析 · 一分一段校准 | 鹿溪联合创新实验室出品
637. [JackGitH/gaokao-advisor](https://github.com/JackGitH/gaokao-advisor) · ★0 · Python — 山东高考志愿填报智能助手 - 基于近3年录取数据的冲/稳/保三档推荐系统
638. [Jakecy/zhiyuan_shanghai](https://github.com/Jakecy/zhiyuan_shanghai) · ★0 · HTML — 志愿填报系统
639. [janetbnbu/gaokaozhiyuan](https://github.com/janetbnbu/gaokaozhiyuan) · ★0 · HTML — help you make the decision
640. [jasonanewcoder/gaokao-volunteer](https://github.com/jasonanewcoder/gaokao-volunteer) · ★0 · Python — 高考志愿填报智能分析。基于全网实时数据，为考生完成信息采集、位次定位、院校粗筛、逐校验证、志愿表生成的全流程。当用户提及高考志愿、填志愿、XX分能上什么学校、排名XXXX想报XX专业等场景时触发。
641. [jasonstudiocn/gaokao-helper](https://github.com/jasonstudiocn/gaokao-helper) · ★0 · JavaScript — 高考志愿填报助手：位次法冲稳保推荐 + 分数查位次 + 中国地图院校分布 + 创新工具（时间旅行/捡漏雷达/志愿沙盘）
642. [jasonstudiocn/gaokao-zhiyuan](https://github.com/jasonstudiocn/gaokao-zhiyuan) · ★0 · JavaScript — 志愿通 · 高考志愿填报助手（Vue3 纯前端，含智能推荐/中国地图/探索决策8大创新功能）
643. [Jasonzyt-Archives/hubei-gaokao-admission-data-2026](https://github.com/Jasonzyt-Archives/hubei-gaokao-admission-data-2026) · ★0 · JavaScript — 2026届湖北高考招生计划及2025届录取数据集（湖北省考试院不公布计划电子版，都6202年了还在用纸质书查学校招生计划😅，丢不丢人，人家浙江excel都直接发出来的）数据爬取自zspt.hubzs.com.cn
644. [jialelan780-cloud/gaokaozhiyuantianbao](https://github.com/jialelan780-cloud/gaokaozhiyuantianbao) · ★0 · TypeScript — gaokaozhiyuan
645. [jiangquiyue-byte/xuefeng-agent-shaanxi](https://github.com/jiangquiyue-byte/xuefeng-agent-shaanxi) · ★0 · Python — 雪峰Agent - AI高考志愿顾问（陕西定制版）
646. [Jiangsansui/gaokaozhiyuan](https://github.com/Jiangsansui/gaokaozhiyuan) · ★0 · Vue — 5.10
647. [JiangTN/music-volunteer](https://github.com/JiangTN/music-volunteer) · ★0 · HTML — 音乐艺考咨询+音乐志愿填报系统
648. [jiangye-rk/admission-system](https://github.com/jiangye-rk/admission-system) · ★0 · Java — 基于 SpringBoot + Vue3 的高校录取数据分析系统，支持 Excel 批量导入、多条件查询、多校对比分析、智能志愿推荐及数据可视化。采用 JWT 认证、Redis 缓存、ECharts 图表，提供完整的录取数据管理与分析解决方案。支持…
649. [jiguangdemo/xzsx-parent](https://github.com/jiguangdemo/xzsx-parent) · ★0 · Java — 山东省高考志愿辅助填报系统
650. [jinglf000/gaokao-zhiyuan](https://github.com/jinglf000/gaokao-zhiyuan) · ★0 · HTML — 河南志愿填报决策信息 · 34专业组深度分析
651. [jinyuanyuan-lab/arch-grad-school-guide-skill](https://github.com/jinyuanyuan-lab/arch-grad-school-guide-skill) · ★0 · HTML — 建筑学考研择校指南 A4 书籍页 Skill：输入院校报考信息，输出 300DPI A4 页面（六维雷达图/录取分数线/初试科目/参考书目/快题真题/择校建议）
652. [JiShiDeDuBai/The-Guide-of-University](https://github.com/JiShiDeDuBai/The-Guide-of-University) · ★0 · JavaScript — 集合GIS实现全国各高校各专业往年录取分数线查询。
653. [jiwuany1996/-](https://github.com/jiwuany1996/-) · ★0 · — — 高考志愿智能分析平台
654. [Jodan-7323/zhejiang2026](https://github.com/Jodan-7323/zhejiang2026) · ★0 · HTML — 浙江2026高考志愿填报工具 - 670分专属
655. [joe9939/zhiyuandaren-open-data-kit](https://github.com/joe9939/zhiyuandaren-open-data-kit) · ★0 · Python — 志愿达人高考公开数据引用格式与 IndexNow 流式提交脚本（深圳元愿科技）
656. [jualay/xuefeng](https://github.com/jualay/xuefeng) · ★0 · — — 高考填报志愿
657. [junenvelop/Consultant-Agent](https://github.com/junenvelop/Consultant-Agent) · ★0 · Java — 一个基于langchain4j的志愿填报助手
658. [junmao759-max/ApplicationSystem](https://github.com/junmao759-max/ApplicationSystem) · ★0 · — — 志愿填报系统
659. [junmao759-max/WechatVolunteerNeed](https://github.com/junmao759-max/WechatVolunteerNeed) · ★0 · JavaScript — 基于微信小程序的志愿填报需要调查问卷
660. [jx0529/gdzk-score](https://github.com/jx0529/gdzk-score) · ★0 · HTML — 广东 3+证书（高职高考）查分 / 定位 / 选校 / 选专业 / 志愿方案的离线安卓 App，含源码与数据脚本
661. [kanfanle233/college-admissions-datasets](https://github.com/kanfanle233/college-admissions-datasets) · ★0 · — — Explore Shanghai college admissions data in CSV format, including score thresholds by major, score-to-rank tables and sample…
662. [kasakukiko/thesis-topic-system](https://github.com/kasakukiko/thesis-topic-system) · ★0 · TypeScript — 毕业论文出题选题系统，支持导师出题、学生单盲志愿填报、智能匹配与冲突调解及结果管理等功能，包含毕设题库机制与AI智能分类分析功能 · 使用 Manus 构建
663. [Kate605690919/college-guide](https://github.com/Kate605690919/college-guide) · ★0 · — — 三年高考，四年志愿
664. [keeper527/gaokao-frontend-v2-draft](https://github.com/keeper527/gaokao-frontend-v2-draft) · ★0 · HTML — 河北志愿 前端重设计V2 四版原型（草稿预览，非正式站）
665. [keeper527/gaokao-hebei-site](https://github.com/keeper527/gaokao-hebei-site) · ★0 · HTML — 河北普通类本科批志愿填报静态站（只读快照，非源码仓）
666. [keeper527/gaokao-volunteer-site](https://github.com/keeper527/gaokao-volunteer-site) · ★0 · JavaScript — 河北普通类本科批志愿填报试验站（静态产物）
667. [keeper527/gaokao-webui](https://github.com/keeper527/gaokao-webui) · ★0 · JavaScript — 河北普通类本科批志愿填报试验系统 - 静态展示站
668. [kejun/gaokao-tool](https://github.com/kejun/gaokao-tool) · ★0 · HTML — 北京高考志愿决策辅助工具 · 2027届物化历 · 纯静态
669. [kejun/xiangxue-gaokao](https://github.com/kejun/xiangxue-gaokao) · ★0 · Vue — 向学：北京高考志愿决策工具，支持历史位次分析、院校与专业探索、志愿沙盘。Vue 3 + TypeScript。
670. [keluoluo-ha/Pathfinder](https://github.com/keluoluo-ha/Pathfinder) · ★0 · Java — **PathFinder** 是一个基于 Spring AI + Vue 3 的**高考志愿填报智能咨询系统**，通过 SSE 流式 AI 对话帮助考生查询位次对应的可选院校。
671. [KevenJan/dragon-gate](https://github.com/KevenJan/dragon-gate) · ★0 · — — 基于AI以及大数据的AI智能志愿填报
672. [KevinRayZ/gaokao-ai-tool](https://github.com/KevinRayZ/gaokao-ai-tool) · ★0 · Python — 高考志愿填报AI分析工具 - 五维度分析+张雪峰框架
673. [kevinyang11101gg/nYIkIAeSsv](https://github.com/kevinyang11101gg/nYIkIAeSsv) · ★0 · — — 【Python计算机毕业设计分享】基于Python的高考志愿填报辅助系统，MySQL Python开发 毕业设计 实战项目【附源码、文档报告、代码讲解】
674. [kevinyang11101gg/oxLltaNFWD](https://github.com/kevinyang11101gg/oxLltaNFWD) · ★0 · — — 【Python计算机毕业设计分享】基于Python的高考志愿填报辅助系统，MySQL Python开发 毕业设计 实战项目【附源码、文档报告、代码讲解】
675. [KF-Liang/studentsystem](https://github.com/KF-Liang/studentsystem) · ★0 · — — 高考录取系统
676. [kzzdy/gaokaozhiyuantianbao](https://github.com/kzzdy/gaokaozhiyuantianbao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
677. [L-wenchao/SpringBoot-ephmpdwohn-Sharing](https://github.com/L-wenchao/SpringBoot-ephmpdwohn-Sharing) · ★0 · Java — 基于SpringBoot+Vue的springboot + 爬虫 高考志愿智能推荐系统(论文+PPT)
678. [L-wenchao/SpringBoot-qtypmxpmku-Sharing](https://github.com/L-wenchao/SpringBoot-qtypmxpmku-Sharing) · ★0 · Java — 基于SpringBoot+Vue的高考志愿智能推荐系统
679. [L-wenchao/SpringBoot-zjtsgaqhtg-Sharing](https://github.com/L-wenchao/SpringBoot-zjtsgaqhtg-Sharing) · ★0 · Java — 基于SpringBoot+Vue的融合多源高校画像数据与协同过滤算法的高考择校推荐系统
680. [lanxin05/simulation-university-admission-system](https://github.com/lanxin05/simulation-university-admission-system) · ★0 · Python — 模拟志愿填报系统
681. [lao0bian/gk](https://github.com/lao0bian/gk) · ★0 · JavaScript — 高考志愿规划师
682. [laohusgkzy/ic28](https://github.com/laohusgkzy/ic28) · ★0 · HTML — 全国28所示范性微电子学院介绍合集（老胡讲高考志愿）
683. [laolei888/zhangxuefeng-gaokao](https://github.com/laolei888/zhangxuefeng-gaokao) · ★0 · Python — 张雪峰智能志愿百科
684. [larryglv/vocab-test](https://github.com/larryglv/vocab-test) · ★0 · HTML — 高考英语词汇自测（单文件网页 + 生词本 + 拼写考查 + 错题本 + 学习计划）
685. [LarryLi-95/exam](https://github.com/LarryLi-95/exam) · ★0 · FreeMarker — 高考志愿信息管理系统
686. [larsoncai/gaokao-volunteer](https://github.com/larsoncai/gaokao-volunteer) · ★0 · JavaScript — 湖北高考志愿历史数据辅助工具：按位次筛选冲稳保院校与专业方向
687. [lcc-666/gaokao](https://github.com/lcc-666/gaokao) · ★0 · Python — 高考志愿填报
688. [leadermao/meno-gaokao-counsellor](https://github.com/leadermao/meno-gaokao-counsellor) · ★0 · — — 高考志愿 reflective-equilibrium counsellor — standalone engine extracted from reflection-game
689. [Lemon-2333/GaoKaoZhiYuanTianBao](https://github.com/Lemon-2333/GaoKaoZhiYuanTianBao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
690. [LeytonYu/UniversityScore](https://github.com/LeytonYu/UniversityScore) · ★0 · Python — 大学高考分数线
691. [LibertychaserUS/bsaa-gaokao-theory](https://github.com/LibertychaserUS/bsaa-gaokao-theory) · ★0 · TypeScript — Choosing under admission uncertainty, treated as a submodular problem. The theory lives apart from the product so the…
692. [LICHENXINYE/-gaokao-application-info-system-](https://github.com/LICHENXINYE/-gaokao-application-info-system-) · ★0 · — — 高考填报信息管理系统
693. [LICHENXINYE/gaokao-application-info-](https://github.com/LICHENXINYE/gaokao-application-info-) · ★0 · — — 高考填报信息管理系统
694. [LICHENXINYE/gaokao-application-info-system](https://github.com/LICHENXINYE/gaokao-application-info-system) · ★0 · — — 高考填报信息管理系统
695. [LICHENXINYE/gaokaotianbaoxinxiguanlixitong](https://github.com/LICHENXINYE/gaokaotianbaoxinxiguanlixitong) · ★0 · C++ — 高考填报信息管理系统
696. [LICHENXINYE/gaokaoxinxitianbao](https://github.com/LICHENXINYE/gaokaoxinxitianbao) · ★0 · — — 高考信息填报
697. [licong-git-dev/gaokao-report-weixin](https://github.com/licong-git-dev/gaokao-report-weixin) · ★0 · HTML — 高考志愿填报智能分析报告
698. [Lieber7802/Henan-Gaokao-data](https://github.com/Lieber7802/Henan-Gaokao-data) · ★0 · Python — 本项目用于把《2025年理科录取统计》这类图片式 PDF 中的招生录取表格，经过 PP-StructureV3 识别和专用后处理，整理成可统计的 Excel。
699. [liguojing112/GaoKaoRecSys](https://github.com/liguojing112/GaoKaoRecSys) · ★0 · PLpgSQL — 高考志愿推荐系统-毕设救火案例
700. [lihualong628/guizhou-volunteer-tool](https://github.com/lihualong628/guizhou-volunteer-tool) · ★0 · — — 贵州高考本科志愿填报筛选工具
701. [liklings/gaokao-volunteer-agent](https://github.com/liklings/gaokao-volunteer-agent) · ★0 · Python — 基于多智能体与 RAG 的高考志愿规划助手 | Multi-agent + RAG assistant for gaokao application planning。
702. [limmpang/gaokao-compass](https://github.com/limmpang/gaokao-compass) · ★0 · Java — 高考志愿罗盘是一款基于 Spring Boot 的高考志愿辅助填报系统，支持分数线分析、院校与专业查询、志愿推荐和方案管理。
703. [linen-jie/-](https://github.com/linen-jie/-) · ★0 · — — 目的为创建一个协助中国学生与家长进行志愿填报工作的一个程序
704. [LingFan11/College-Entrance-Exam-Registration-and-Graduate-Program-Selection](https://github.com/LingFan11/College-Entrance-Exam-Registration-and-Graduate-Program-Selection) · ★0 · Java — 高考报名填志愿、研究生选择导师和学校信息
705. [LinJiangEL/ExamSearcher](https://github.com/LinJiangEL/ExamSearcher) · ★0 · Python — 一个江苏高考录取查询工具。
706. [linxiaoyige/zhaosheng](https://github.com/linxiaoyige/zhaosheng) · ★0 · — — 这是一个公开的关于高考招生咨询的测试集
707. [linyiyi-011/gaokao-map](https://github.com/linyiyi-011/gaokao-map) · ★0 · — — The website used to record my classmates' college entrance examination admission results
708. [littlewangxiang/wx_school](https://github.com/littlewangxiang/wx_school) · ★0 · Java — 志愿填报
709. [liuecsi-cmyk/college-filling](https://github.com/liuecsi-cmyk/college-filling) · ★0 · — — 高考志愿填报
710. [liuecsi-cmyk/zhejiangzhiyuan](https://github.com/liuecsi-cmyk/zhejiangzhiyuan) · ★0 · — — 高考志愿填报数据库系统
711. [liuguanghui0226/liuguanghui0226.github.io](https://github.com/liuguanghui0226/liuguanghui0226.github.io) · ★0 · HTML — 全国高考志愿智能推荐入口
712. [liushuai1226-alt/ai-gaokao-advisor](https://github.com/liushuai1226-alt/ai-gaokao-advisor) · ★0 · TypeScript — AI 高考志愿顾问 — 会追问会分析敢说真话
713. [liushuisheng/gaokao-helper](https://github.com/liushuisheng/gaokao-helper) · ★0 · — — 高考志愿小助手：一个基于公开数据的高考分数线、位次和志愿填报参考工具
714. [Liyucheng1997/179_lab-gaokao-zhiyuan](https://github.com/Liyucheng1997/179_lab-gaokao-zhiyuan) · ★0 · JavaScript — 高考志愿填报分析系统：冲稳保智能推荐 · 交互式地图选校 · 专业与未来方向分析（纯前端零依赖）
715. [llc6666/gk-gaokao](https://github.com/llc6666/gk-gaokao) · ★0 · Python — 志愿初筛工具
716. [LMD0924/AdmitAtlas](https://github.com/LMD0924/AdmitAtlas) · ★0 · Vue — Gaokao admission data atlas and volunteer matching platform (Spring Cloud + Vue3)
717. [loadingercfk7j/Juuuusperx](https://github.com/loadingercfk7j/Juuuusperx) · ★0 · — — (APP version)高考志愿辅助填报系统 用户：高考考生（山东、江西、安徽三省，有待补充） 背景：为了更好地服务考生的志愿填报，为考生个性化推荐学校与专业，帮助其快速获得所需要的高校信息，为考生提供报考决策参考，开发此系统
718. [loggeding/jishu-admin-645](https://github.com/loggeding/jishu-admin-645) · ★0 · JavaScript — (免费分享)基于java的信访管理系统的设计与实现-基于javaweb技术与SSM框架的智慧商城平台的设计与实现-基于SSM的NEUQ宿舍管理系统的设计与实现2023-基于Java访问数据库应用的研究-基于Java的在线网课管理系统-基于JavaEE的传统…
719. [loggeding/yingyu-site-4fe](https://github.com/loggeding/yingyu-site-4fe) · ★0 · JavaScript — (免费分享)校园一卡通密钥管理系统ssm-爱尚美家家具购物网站的设计与实现-互联网专家服务平台-基于B_S的高考志愿咨询平台的设计与实现-基于j2ee的问卷调查系统-基于java web…
720. [longlongjiu/iszhiyuan](https://github.com/longlongjiu/iszhiyuan) · ★0 · — — 高考辅助志愿
721. [longmai-pro/shufa-zhaosheng](https://github.com/longmai-pro/shufa-zhaosheng) · ★0 · CSS — 写心书院｜深圳李老师书法招生官网（江苏赵振五体高清真迹×3-6月中高考卷面提分×软笔起飞×古琴配乐）
722. [longsuyaun/gaokao-assistant](https://github.com/longsuyaun/gaokao-assistant) · ★0 · JavaScript — 2026福建高考志愿填报助手
723. [LOTTO1010/School](https://github.com/LOTTO1010/School) · ★0 · — — 高校志愿填报项目。
724. [lujinwei/myproject](https://github.com/lujinwei/myproject) · ★0 · Vue — 高考志愿学校系统
725. [luocen11/haust-luochen-admission](https://github.com/luocen11/haust-luochen-admission) · ★0 · HTML — 河科大洛尘志愿填报系统 - 基于2025年在豫官方录取数据的智能志愿推荐（冲/稳/保）、专业录取数据库与就业分析
726. [luochan1028/gaokao-volunteer](https://github.com/luochan1028/gaokao-volunteer) · ★0 · Java — 高考志愿填报网站 - Spring Boot + Vue
727. [luojiahuli/gaokao-knowledge-graph](https://github.com/luojiahuli/gaokao-knowledge-graph) · ★0 · HTML — 高考志愿知识图谱 - 基于十五五计划的多智能体分析系统
728. [lwh5141/zhiyuanbang](https://github.com/lwh5141/zhiyuanbang) · ★0 · TypeScript — 高考志愿填报助手 — 前端 V1.0 MVP（React 18 + TypeScript + Vite）
729. [ly2601620664/lanchat4j-agent](https://github.com/ly2601620664/lanchat4j-agent) · ★0 · HTML — 高考志愿填报agent
730. [lyhtakeashot/three-one-assistant](https://github.com/lyhtakeashot/three-one-assistant) · ★0 · HTML — 浙江三位一体（学考+校测+高考）报考辅助系统：15所院校数据、综合分计算器、冲稳保筛选、树洞社区、PWA离线可用，附带开放数据包（JSON/CSV/Markdown）
731. [lyw-xz/JAVA-gvpyqvqfol-Python](https://github.com/lyw-xz/JAVA-gvpyqvqfol-Python) · ★0 · Java — 基于SpringBoot+Vue的springboot + 爬虫 高考志愿智能推荐系统(论文+PPT)
732. [lyw-xz/JAVA-lugmnluezd-Python](https://github.com/lyw-xz/JAVA-lugmnluezd-Python) · ★0 · Java — 基于SpringBoot+Vue的高考志愿智能推荐系统
733. [lyw-xz/JAVA-sbzwrbizty-Python](https://github.com/lyw-xz/JAVA-sbzwrbizty-Python) · ★0 · Java — 基于SpringBoot+Vue的大学志愿填报系统
734. [lyw-xz/JAVA-zcdixzsfvn-Python](https://github.com/lyw-xz/JAVA-zcdixzsfvn-Python) · ★0 · Java — 基于SpringBoot+Vue的融合多源高校画像数据与协同过滤算法的高考择校推荐系统
735. [lz20080830-dotcom/gaokao-zhiyuan](https://github.com/lz20080830-dotcom/gaokao-zhiyuan) · ★0 · HTML — 高考志愿查询助手：订单班/定向培养「冲稳保」匹配，69 个项目 + 31 省政策，用工性质、服务年限、违约风险一目了然（纯静态单页）
736. [lzx12316/java-ldym-49ae](https://github.com/lzx12316/java-ldym-49ae) · ★0 · — — java灵动源码-平行志愿填报系统｜完整源码加微信 ir9372
737. [M-CPU-boop/-](https://github.com/M-CPU-boop/-) · ★0 · — — 高考志愿填报
738. [mahe7980-dev/gaokao-3500](https://github.com/mahe7980-dev/gaokao-3500) · ★0 · TypeScript — 高考单词3500消除计划
739. [makejet2023/college-volunteer-query](https://github.com/makejet2023/college-volunteer-query) · ★0 · HTML — 高考志愿查询系统
740. [makejet2023/gkzy](https://github.com/makejet2023/gkzy) · ★0 · — — 高考志愿查询系统-gimi
741. [MakerLDH/AspirationMatch](https://github.com/MakerLDH/AspirationMatch) · ★0 · — — 志愿填报最佳匹配，高校直通无忧选择！
742. [malaxiya20250530-glitch/ai_zhiyuan_system](https://github.com/malaxiya20250530-glitch/ai_zhiyuan_system) · ★0 · Dart — 🎓 AI 高考志愿推荐系统 - Flutter App + Python AI 后端
743. [manman0825/gaokao-system](https://github.com/manman0825/gaokao-system) · ★0 · Python — 福建高考志愿填报系统
744. [Maoshuyong/gaokao-expert-h5](https://github.com/Maoshuyong/gaokao-expert-h5) · ★0 · JavaScript — AI高考志愿填报专家助手H5
745. [markzu911/Y_zhiyuantianbao](https://github.com/markzu911/Y_zhiyuantianbao) · ★0 · JavaScript — AI智能志愿填报助手
746. [mason0315/Consultant](https://github.com/mason0315/Consultant) · ★0 · HTML — 基于 LangChain4j 与阿里云通义千问大模型开发的“志愿填报大师”。实现多轮对话、RAG 招录政策知识库检索、以及自动预约咨询的 Function Calling 功能。
747. [mathnice/gaokaozhiyuan](https://github.com/mathnice/gaokaozhiyuan) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
748. [maxchen-127/gaokao-assistant](https://github.com/maxchen-127/gaokao-assistant) · ★0 · Python — 志愿助手
749. [maxchen-127/gaokao-assistant-v2](https://github.com/maxchen-127/gaokao-assistant-v2) · ★0 · Python — 志愿助手v2
750. [melodyjerry/Admission_Inquiry](https://github.com/melodyjerry/Admission_Inquiry) · ★0 · — — :tada: 某省份高考录取预测小工具
751. [Mh4691434/Gaokaozhiyuan](https://github.com/Mh4691434/Gaokaozhiyuan) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
752. [Mh4691434/Gaokaozhiyuan2](https://github.com/Mh4691434/Gaokaozhiyuan2) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
753. [Mh4691434/Gaokaozhiyuan3](https://github.com/Mh4691434/Gaokaozhiyuan3) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
754. [Mh4691434/Gaokaozhiyuan4](https://github.com/Mh4691434/Gaokaozhiyuan4) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
755. [miaomaioji/Gaokao-Volunteer-Planner](https://github.com/miaomaioji/Gaokao-Volunteer-Planner) · ★0 · HTML — 🎓 单文件 · 零依赖 · 可离线的高考志愿填报规划工具：多方案管理、院校/专业组两级表、按位次自动判冲稳保+风险灯、选科校验、地区可视化、夜间模式，数据全程仅存本地浏览器。
756. [MicalLee0415/gaokao-advisor](https://github.com/MicalLee0415/gaokao-advisor) · ★0 · Python — 高考志愿填报分析 OpenCode Skill - 30+问题调研 + 6步分析引擎 + 智库风格PDF报告
757. [minxuanbo/gradmatch](https://github.com/minxuanbo/gradmatch) · ★0 · C# — 毕业设计师生双选系统，支持课题发布、志愿填报、教师审核与结果公布。
758. [MirinZeng/gaokao-volunteer-agent](https://github.com/MirinZeng/gaokao-volunteer-agent) · ★0 · Python — 基于 LangChain、混合 RAG、真实招生数据与四层记忆的高考志愿填报 Agent
759. [MNorthk/--](https://github.com/MNorthk/--) · ★0 · — — 高考各高校分数线查询手机网页版
760. [MNorthk/minimum-passing-score](https://github.com/MNorthk/minimum-passing-score) · ★0 · — — 高考各高校分数线查询
761. [moomshue/SPirngboot_vue](https://github.com/moomshue/SPirngboot_vue) · ★0 · Java — 大学志愿填报系统
762. [MORRYZ07/Zhang-Xuefeng-Uncle-Bao-College-Application-Agent-Distilled-](https://github.com/MORRYZ07/Zhang-Xuefeng-Uncle-Bao-College-Application-Agent-Distilled-) · ★0 · HTML — Custom-built Gaokao & study-abroad application Agent that covers all your university-filling needs. We have distilled the core…
763. [mortal0210/voluntary_recommendation_system](https://github.com/mortal0210/voluntary_recommendation_system) · ★0 · HTML — 高考志愿智能推荐系统
764. [MQCCharness/gaokao](https://github.com/MQCCharness/gaokao) · ★0 · JavaScript — 高考志愿填报的galgame
765. [Mrstongtong828/xiaochengxu3.0](https://github.com/Mrstongtong828/xiaochengxu3.0) · ★0 · JavaScript — 这是一个高考志愿填报的小程序
766. [MT-starful/universityApplicationGuidance](https://github.com/MT-starful/universityApplicationGuidance) · ★0 · JavaScript — 高考志愿填报辅导
767. [Mungeryang/BSUS](https://github.com/Mungeryang/BSUS) · ★0 · HTML — 信息系统分析与设计项目成果-高考志愿推荐系统
768. [myt-dev/gaokao-advisor](https://github.com/myt-dev/gaokao-advisor) · ★0 · HTML — 高考志愿填报智能分析助手 - 一键安装页面
769. [n92cr6g57v-pixel/gaokao](https://github.com/n92cr6g57v-pixel/gaokao) · ★0 · JavaScript — 高考志愿填报助手
770. [nameme0jerry/zxfgaokao](https://github.com/nameme0jerry/zxfgaokao) · ★0 · — — 张雪峰（1984-2026）高考志愿填报方法论提炼。基于9本书+51讲B站课程+50+案例深度调研，生成可运行的人物思维Skill。
771. [nanolining-maker/exam-volunteer-app](https://github.com/nanolining-maker/exam-volunteer-app) · ★0 · — — Claude Code skill for building exam volunteer / school admission recommendation apps. Covers data collection, rank-based…
772. [ncxp2027/renjiao-gaokao-score-coach](https://github.com/ncxp2027/renjiao-gaokao-score-coach) · ★0 · — — 人教版高中名师课堂+提分笔记+学习计划等
773. [neo-cloud-ai/ScholaCompass](https://github.com/neo-cloud-ai/ScholaCompass) · ★0 · JavaScript — 学途罗盘 - 高考志愿填报助手
774. [neuhelper/UniversityHelper](https://github.com/neuhelper/UniversityHelper) · ★0 · HTML — 采用xamarin开发的跨平台移动应用程序，用于企业定制的高考填报的个性化辅助工具
775. [nexaforgelab/gaokao-volunteer-agent](https://github.com/nexaforgelab/gaokao-volunteer-agent) · ★0 · Python — 中国高考志愿填报多 Agent 辅助分析系统（OpenClaw / Hermes 兼容）
776. [nick83510/gaokao-h5](https://github.com/nick83510/gaokao-h5) · ★0 · HTML — 陕西2025高考志愿填报评分H5
777. [nickshenty/taiyuanzhongkao](https://github.com/nickshenty/taiyuanzhongkao) · ★0 · HTML — 太原中考报名是一款根据学生预估分数来指导学生中考报名的小程序，我们用特定的算法根据太原市各个学校历史录取分数线来预测新一年可能的录取分数线，用户输入自己预估的中考分数后，程序按照预测算法和特定的报名规则给出志愿报名推荐方案
778. [Nilaomei-J/gaokao](https://github.com/Nilaomei-J/gaokao) · ★0 · — — 高考填报志愿
779. [Ninetailedcatfox/starmap-goai](https://github.com/Ninetailedcatfox/starmap-goai) · ★0 · HTML — 星图·择途 StarMap - GOAI 世界人工智能开源大赛 Boundless Agents AI+教育 参赛作品：基于多智能体的高考志愿与未来职业导航系统
780. [Ning565/sdgk](https://github.com/Ning565/sdgk) · ★0 · HTML — 山东高考志愿服务平台
781. [nolanmjk/pursuing](https://github.com/nolanmjk/pursuing) · ★0 · JavaScript — Pursuing - 高考志愿填报助手，位次换算·科学填报·追逐梦想
782. [NumInvis/Spiral](https://github.com/NumInvis/Spiral) · ★0 · Python — 志愿填报Agent报告生成
783. [opsadamgreenzgjp/JAVA-gdbkf-DAIMA](https://github.com/opsadamgreenzgjp/JAVA-gdbkf-DAIMA) · ★0 · Java — 基于SpringBoot+Vue的springboot + 爬虫 高考志愿智能推荐系统(论文+PPT)
784. [opsadamgreenzgjp/JAVA-pwjsw-DAIMA](https://github.com/opsadamgreenzgjp/JAVA-pwjsw-DAIMA) · ★0 · Java — 基于SpringBoot+Vue的大学志愿填报系统
785. [orashing/yewen](https://github.com/orashing/yewen) · ★0 · JavaScript — 高考志愿规划全链路
786. [organizationings/chengzhen-admin-b56](https://github.com/organizationings/chengzhen-admin-b56) · ★0 · JavaScript — (免费) 同城蔬菜配送管理系统研究+jsp 基于ssm的电影评论系统+vue 基于SSM框架的民宿预订管理系统设计与实现+vue 基于java的珠宝购物网站系统的建设+jsp 班级事务管理系统 大健康老年公寓管理系统 高校课程评价系统…
787. [organizationings/linye-system-5e1](https://github.com/organizationings/linye-system-5e1) · ★0 · JavaScript — (免费) “众优”大学生家教平台的设计与实现 基于JSP的校园宿舍电费缴纳系统 基于SSM的医药管理系统 基于SSM的“昭愿”甜品店销售管理系统 校园一卡通密钥管理系统ssm 爱尚美家家具购物网站的设计与实现 互联网专家服务平台…
788. [organizationings/student-xuanke-76e](https://github.com/organizationings/student-xuanke-76e) · ★0 · JavaScript — (免费) 基于Java Web的老年人健康管理系统的设计与实现2023 基于J2EE架构的超市订单后台理系统 高考志愿选择辅助系统 高考志愿辅助填报系统 高校隔离宿舍管理系统 高校毕业生就业管理系统的设计与实现录像 餐饮管理系统的设计与实现 飞机订票系统…
789. [osss177/hongzhizhi-gaokao-website](https://github.com/osss177/hongzhizhi-gaokao-website) · ★0 · HTML — 贵州宏智志高考志愿填报咨询中心官网
790. [panchoxiao/xz](https://github.com/panchoxiao/xz) · ★0 · — — 西藏自治区普通高校招生考试信息管理系统(考生端)
791. [PatriotBo/gaokao-guide-2026](https://github.com/PatriotBo/gaokao-guide-2026) · ★0 · HTML — 2026年河北高考志愿填报指南 - 为沙河一中男生量身定制（预估400分·物化生组合）
792. [Pengpeng-li121/gaokaozhiyuantianbaoxitong](https://github.com/Pengpeng-li121/gaokaozhiyuantianbaoxitong) · ★0 · — — gkzytbxt
793. [pfeffermominee690-afk/volunteer-explorer](https://github.com/pfeffermominee690-afk/volunteer-explorer) · ★0 · TypeScript — 高考志愿探索 Web App
794. [phoebe336/gaokao-planner-2028](https://github.com/phoebe336/gaokao-planner-2028) · ★0 · HTML — 2028高考计划
795. [php-xiaodi/gaokao-jiangsu](https://github.com/php-xiaodi/gaokao-jiangsu) · ★0 · HTML — 江苏高考志愿参考（物理等科目类）
796. [PingWorkStudio/gaokao_python](https://github.com/PingWorkStudio/gaokao_python) · ★0 · — — 全国高考数据 ，各大院校高考数据，录取情况学校情况等等
797. [Point-tree/aspiration](https://github.com/Point-tree/aspiration) · ★0 · Vue — 高考志愿填报系统
798. [Polors/HenanGaoKao](https://github.com/Polors/HenanGaoKao) · ★0 · HTML — 河南高考志愿分析
799. [q1uxu/gaokao](https://github.com/q1uxu/gaokao) · ★0 · Python — 广东省高考专项计划 PDF 数据导入工具
800. [q293141256/ivt-ai-predict](https://github.com/q293141256/ivt-ai-predict) · ★0 · HTML — IVT AI高考志愿预测
801. [qaq022/page00](https://github.com/qaq022/page00) · ★0 · HTML — 高考志愿填报指北
802. [qddxx/gaokaozhiyuan](https://github.com/qddxx/gaokaozhiyuan) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
803. [qeqenn/zytb_website](https://github.com/qeqenn/zytb_website) · ★0 · HTML — 志愿填报网站
804. [qfwxt/gkbaokuo](https://github.com/qfwxt/gkbaokuo) · ★0 · — — 高考报考指南针 - 龙虾运营
805. [qie-ye/diandian-shengxue](https://github.com/qie-ye/diandian-shengxue) · ★0 · Java — 点点升学 · AI 报告模板引擎：Spring Boot 4 + AgentScope Java 2.0 全自动生成 K12/高考诊断报告 PDF（学业定位/志愿填报/志愿诊断）
806. [Qiuyiheng/jining-score-2026](https://github.com/Qiuyiheng/jining-score-2026) · ★0 · HTML — 济宁城区高中录取分数线数据驾驶舱
807. [qkaa233133-art/kaola-education-site](https://github.com/qkaa233133-art/kaola-education-site) · ★0 · CSS — 考啦教育广东高职高考招生官网静态版，部署于 Cloudflare Pages。
808. [qq69154565/university](https://github.com/qq69154565/university) · ★0 · — — `university` 这个 skill 主要是用来查大学信息、做学校背景整理和官方来源核验。它可以帮你快速找到一所学校的简介、历史、办学定位、校区和优势方向，也能处理招生政策、专业项目、高考志愿、海外申请这些更复杂的问题…
809. [QQ767172261/The-summary-table-of-employment-direction-analysis-data-for-university-applications-for-various-prof](https://github.com/QQ767172261/The-summary-table-of-employment-direction-analysis-data-for-university-applications-for-various-prof) · ★0 · — — 大学报考各个专业课程，就业方向解析数据汇总表，属于专业选项和志愿填报的重要工具。
810. [qrfttx7jpg-rgb/hnjm-major-recommend](https://github.com/qrfttx7jpg-rgb/hnjm-major-recommend) · ★0 · HTML — 河南经贸职业学院 · 专业推荐系统 — 基于高考分数和位次的智能专业匹配
811. [qrfttx7jpg-rgb/ny-medical-college](https://github.com/qrfttx7jpg-rgb/ny-medical-college) · ★0 · HTML — 南阳医学高等专科学校 - 高考专业推荐系统
812. [quanxiang2008/quanxiang2008.github.io](https://github.com/quanxiang2008/quanxiang2008.github.io) · ★0 · HTML — 湖南单招录取分数线汇总 2026
813. [queenie870807/shanghai-zk](https://github.com/queenie870807/shanghai-zk) · ★0 · HTML — 上海中考信息：录取分数线查询站及调研报告
814. [racle257/gaokao-zhiyuan](https://github.com/racle257/gaokao-zhiyuan) · ★0 · HTML — 河南物化119000志愿方案(定稿·可拖动排序)
815. [randypanding/hainan-mingda-platform](https://github.com/randypanding/hainan-mingda-platform) · ★0 · HTML — 海南明大教育官网复刻 + 统一后端(Express) + 中考志愿填报微信小程序。网站与小程序共用同一套 API。
816. [raymond339/openclaw-skill](https://github.com/raymond339/openclaw-skill) · ★0 · Python — 高考志愿填报（含浙江2025年一/二段线）
817. [RealRayLin/GaoKaoHelper-AIzyj-website](https://github.com/RealRayLin/GaoKaoHelper-AIzyj-website) · ★0 · TypeScript — 金榜名 · AI志愿家 -
818. [RESTTIMEE/Volunteer-to-fill-in-the-Gaokao-agent](https://github.com/RESTTIMEE/Volunteer-to-fill-in-the-Gaokao-agent) · ★0 · Python — 基于 LangGraph 的 AI Agent，为江西省 50 万考生提供智能志愿填报建议。采用 ReAct 推理循环，集成 8 个专业工具（分数分析、录取查询、概率计算等），实现自主推理、动态工具选择、多轮记忆、反思纠错四大 Agent 核心特性。后端…
819. [Riversnow0505/gaokao-volunteer-logic](https://github.com/Riversnow0505/gaokao-volunteer-logic) · ★0 · HTML — 高考志愿的底层逻辑：不是选专业，是做资源配置
820. [RobinLu-hhh/gaokao-ai-rag-recommender](https://github.com/RobinLu-hhh/gaokao-ai-rag-recommender) · ★0 · Python — 基于 DeepSeek、BGE-M3、Qdrant 和 FastAPI 构建的中国高考志愿 AI 推荐系统，支持 Dense + Sparse 混合检索、RRF 融合、Cross-Encoder 精排，以及冲稳保垫四档个性化推荐。
821. [RobinLu-hhh/gaokao-app-demo](https://github.com/RobinLu-hhh/gaokao-app-demo) · ★0 · — — 高考志愿填报appdemo
822. [ROOx70/web](https://github.com/ROOx70/web) · ★0 · JavaScript — 面向重庆高职分类考试的个人刷题与备考网站：语文/数学/英语/C语言/计算机网络题库，支持填空与多选、错题本、学习分析、高考冲刺计划、每日安排和每周复盘。
823. [Sage-an/-](https://github.com/Sage-an/-) · ★0 · — — 高考志愿
824. [sasa416/recall-ai](https://github.com/sasa416/recall-ai) · ★0 · Python — 忆选 Recall AI — 面向高三毕业生的 AI 志愿填报助手：性格画像 + 双轨记忆 + 一键冲稳保方案 + SenseVoice 语音答疑
825. [sbsbxiao/College-Application-System](https://github.com/sbsbxiao/College-Application-System) · ★0 · — — 高考志愿填报系统
826. [sdwww/score_spider](https://github.com/sdwww/score_spider) · ★0 · Python — 获取高考院校专业的相关录取信息
827. [sea-Tide/consultant](https://github.com/sea-Tide/consultant) · ★0 · HTML — ai志愿填报顾问
828. [seven-ru7/zjgk-volunteer](https://github.com/seven-ru7/zjgk-volunteer) · ★0 · Python — 2026 浙江省高考志愿模拟填报系统
829. [shadow-sekiro/Zhangxuefeng-AI-gaokao-Windows-](https://github.com/shadow-sekiro/Zhangxuefeng-AI-gaokao-Windows-) · ★0 · Batchfile — 是这位大佬的Windows版
830. [shawnancy/zhangxuefeng-skill](https://github.com/shawnancy/zhangxuefeng-skill) · ★0 · HTML — 张雪峰.skill — 问雪峰·对话式高考志愿匹配 | 位次→冲稳保学校名单 | 公益纪念项目
831. [shawroger/gaokao](https://github.com/shawroger/gaokao) · ★0 · TypeScript — 宁国中学历年高考录取数据 （展示）
832. [shen20260409/zhangxuefeng-chat](https://github.com/shen20260409/zhangxuefeng-chat) · ★0 · HTML — 了解高考相关资讯
833. [shenbo33/ExamDirect](https://github.com/shenbo33/ExamDirect) · ★0 · — — 高考报考指南
834. [shengdabai/Gaokao-600](https://github.com/shengdabai/Gaokao-600) · ★0 · TypeScript — 🎯 高考冲刺 600 分:面向高三学生的 AI 网页学习伴侣——智能作文批改、错题间隔重复、个性化学习计划
835. [shengdabai/Gaokao-Assistant](https://github.com/shengdabai/Gaokao-Assistant) · ★0 · TypeScript — AI 对话式高考志愿填报助手：基于 2025 青海省真实招生计划数据，帮考生家长精准选院校选专业
836. [ShengrenHOU/AI-ZhangXuefeng](https://github.com/ShengrenHOU/AI-ZhangXuefeng) · ★0 · Python — Dialogue-first gaokao planning assistant with deterministic recommendation core and governed knowledge layers.
837. [Shennaitong-wangchao/gaokao-cockpit](https://github.com/Shennaitong-wangchao/gaokao-cockpit) · ★0 · Swift — 本地优先的 iOS 高考学习驾驶舱：计划、专注、错题、Prompt 与本地备份
838. [shenxiu666/College-University-application-planning-service](https://github.com/shenxiu666/College-University-application-planning-service) · ★0 · — — 专为江西省高考考生设计的志愿填报规划工具。输入高考分数与选科，系统根据官方“一分一段表”自动换算近三年等效分，精准展示可报考的大学和专业，并提供大学详情、历史记录、收藏等贴心功能
839. [shesl-tinkerland/gaokao-zhiyuan-recommender](https://github.com/shesl-tinkerland/gaokao-zhiyuan-recommender) · ★0 · Python — 基于多维数据分析与推荐算法的高考志愿填报辅助系统，支持分数线预测与个性化志愿推荐
840. [Shiinainori/GKagent](https://github.com/Shiinainori/GKagent) · ★0 · Python — 帮助浙江省普通类高考学生准备的志愿填报skill，这里是样例，具体agent在coze
841. [shileibiz/zhinan](https://github.com/shileibiz/zhinan) · ★0 · Python — 志愿指南 — 高考志愿填报数据平台
842. [shiper-rmh/ai-volunteer-agent](https://github.com/shiper-rmh/ai-volunteer-agent) · ★0 · HTML — 面向山东新高考的可评测、可解释志愿填报 AI Agent，包含 Tool Calling、混合 RAG、工作流、会话记忆与评测。
843. [shiper-rmh/ai-volunteer-consultant](https://github.com/shiper-rmh/ai-volunteer-consultant) · ★0 · Java — AI高考志愿填报助手
844. [shiyecoder/a-096-springboot-college-entrance-volunteer](https://github.com/shiyecoder/a-096-springboot-college-entrance-volunteer) · ★0 · — — 基于SpringBoot+Vue的基于SpringBoot+Vue高考志愿填报系统｜项目 A-096｜功能展示与源码领取
845. [shiyecoder/a-214-springboot-college-entrance-volunteer-recommendation](https://github.com/shiyecoder/a-214-springboot-college-entrance-volunteer-recommendation) · ★0 · — — 基于SpringBoot+Vue的高考志愿推荐系统设计与实现｜项目 A-214｜功能展示与源码领取
846. [shiyuanyeming-hub/sprite-gaokao](https://github.com/shiyuanyeming-hub/sprite-gaokao) · ★0 · Python — 雪碧：开源高考志愿决策助手，帮助考生结构化分析分数、位次、选科、预算与志愿风险。
847. [shuangyulin/Volunteer-recommendation-for-data-mining](https://github.com/shuangyulin/Volunteer-recommendation-for-data-mining) · ★0 · Vue — 基于数据挖掘的高考志愿推荐系统的设计与实现_3ri592gf-25带文档-大数据-深度学习-毕业源码案例设计
848. [shuo8303/gaokao_admission_predictor](https://github.com/shuo8303/gaokao_admission_predictor) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
849. [sinE0X/AppForCEE](https://github.com/sinE0X/AppForCEE) · ★0 · — — 高考志愿填报助手
850. [skydownacai/Gaokao_BBS](https://github.com/skydownacai/Gaokao_BBS) · ★0 · — — 高考志愿填报平台
851. [skyhumarvel/gaokao-zhiyuan](https://github.com/skyhumarvel/gaokao-zhiyuan) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
852. [sleepybear1113/gaokao-recommend-zhiyuan](https://github.com/sleepybear1113/gaokao-recommend-zhiyuan) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
853. [smallwater999/-](https://github.com/smallwater999/-) · ★0 · Python — 高考志愿辅助Agent
854. [Smiling-Jedi/gaokao-demo](https://github.com/Smiling-Jedi/gaokao-demo) · ★0 · HTML — 山西高考志愿落地页·原型演示
855. [smithrichardlvzzw4489-ops/kaoyan](https://github.com/smithrichardlvzzw4489-ops/kaoyan) · ★0 · — — 考研志愿填报 & 调剂指导（最直接平替，2026最热）
856. [sol-walker00/AI-](https://github.com/sol-walker00/AI-) · ★0 · — — 张雪峰老师永远离开了我们，但他的方法论不该消失。ReAct智能体架构，内置31省高考数据+49专业分析+10条核心方法论。帮每一个迷茫的普通家庭孩子，继续听到那句"我跟你说实话"。
857. [solarawu/sunshine-gaokao-scraper](https://github.com/solarawu/sunshine-gaokao-scraper) · ★0 · Python — 爬取阳光高考院校满意度/Scraping university satisfaction ratings from Sunshine Gaokao
858. [songyu00yo/guizhou-gaokao-predictor](https://github.com/songyu00yo/guizhou-gaokao-predictor) · ★0 · Python — 贵州物理类高考志愿预测与决策辅助系统
859. [Spico197/gaokao2026-major-guide](https://github.com/Spico197/gaokao2026-major-guide) · ★0 · HTML — 给普通小孩的志愿填报指南（2026）
860. [Squirrelll985/bsus-admissions](https://github.com/Squirrelll985/bsus-admissions) · ★0 · Java — BSUS · 高校志愿填报系统｜教学源码、运行说明和项目展示
861. [srsman/gaokao-3](https://github.com/srsman/gaokao-3) · ★0 · Python — 爬取高考网广东省内高校信息、各高校往年分数线
862. [Starry-life/kaokao-Liu](https://github.com/Starry-life/kaokao-Liu) · ★0 · HTML — 高考志愿填报
863. [sunecom/gaokao](https://github.com/sunecom/gaokao) · ★0 · TypeScript — gaokao志愿填报
864. [SUnSUmmerX/cug2019](https://github.com/SUnSUmmerX/cug2019) · ★0 · HTML — 地大2019高考录取情况图
865. [SUnSUmmerX/CUGmap2019](https://github.com/SUnSUmmerX/CUGmap2019) · ★0 · — — 地大2019高考录取情况图
866. [sunwanjing605-byte/gaokao-guide](https://github.com/sunwanjing605-byte/gaokao-guide) · ★0 · HTML — 高考志愿填报书 HTML 页面
867. [sunyiliu/-](https://github.com/sunyiliu/-) · ★0 · C++ — 江苏高考志愿填报推荐网站
868. [SuperNLZ/pdf_2_excel](https://github.com/SuperNLZ/pdf_2_excel) · ★0 · Python — python代码， 把pdf转成excel。 样例中是对2027年高考招生的一份pdf进行转换，主要解决了4个问题： 去处水印 识别pdf内容，转成excel 处理特殊的识别问题，比如第99页，”北京“识别成”北京北“ 等问题 添加烟囱测试
869. [Sxf978/tb](https://github.com/Sxf978/tb) · ★0 · TypeScript — 志愿填报
870. [Tan6389/gaokao-volunteer](https://github.com/Tan6389/gaokao-volunteer) · ★0 · Vue — 为了方便河南考生选择院校，我身为高中生，独自开发了这个项目。
871. [TANG610/gaokao](https://github.com/TANG610/gaokao) · ★0 · Python — 高考志愿填报应用及 RAG 系统方案
872. [TAO-0403/gk](https://github.com/TAO-0403/gk) · ★0 · — — 高考志愿推荐系统
873. [Tateding/-gaokao-investment](https://github.com/Tateding/-gaokao-investment) · ★0 · HTML — University admissions and graduate employment signals in China, covering 4.5 million records across 31 provincial regions from…
874. [tawnling/Gaokao_Gradeline](https://github.com/tawnling/Gaokao_Gradeline) · ★0 · Python — 高考分数线的数据采集和分析
875. [tengxing/University-professional-distribution-map](https://github.com/tengxing/University-professional-distribution-map) · ★0 · — — 全国高校分布图，高校专业的分布，分数排名等，旨在为高考考生提供一个志愿填报参考
876. [TerryDerchine/career-assessment](https://github.com/TerryDerchine/career-assessment) · ★0 · TypeScript — 新高考升学专业选择测评系统
877. [The-King-A/exam-consultant-langchain4j](https://github.com/The-King-A/exam-consultant-langchain4j) · ★0 · — — 一个高考志愿助手(结合langchain4j)
878. [theneao/gaokao-jianlou-analyzer](https://github.com/theneao/gaokao-jianlou-analyzer) · ★0 · Python — 高考招生计划捡漏分析 - OCR招生数据→招生计划对比→捡漏机会筛选（以河南为例）。实验性项目，OCR准确率有限。
879. [thisDy/gaokao-2026-mindmap](https://github.com/thisDy/gaokao-2026-mindmap) · ★0 · HTML — 2026高考志愿填报讲座思维导图
880. [thisDy/gaokao-mindmap](https://github.com/thisDy/gaokao-mindmap) · ★0 · HTML — 高考志愿填报讲座思维导图
881. [tiany-z/volunteer-aid](https://github.com/tiany-z/volunteer-aid) · ★0 · — — 高考志愿智能决策系统 前端vue cli 3 后端nodejs mysql
882. [tizzyT1/gaokaoAgent-backend](https://github.com/tizzyT1/gaokaoAgent-backend) · ★0 · Python — 高考报考后端项目
883. [tjy-meow/baokaotong123](https://github.com/tjy-meow/baokaotong123) · ★0 · HTML — 豹考通123官网 - 高考志愿查询工具
884. [tkRRRRRR/volunteer](https://github.com/tkRRRRRR/volunteer) · ★0 · Java — 基于 Spring Boot 与 Vue 的 高考志愿填报辅助系统毕业设计
885. [TLPxiaowangzi/gaokao-advic](https://github.com/TLPxiaowangzi/gaokao-advic) · ★0 · — — 刘骁祺 2026高考志愿推荐
886. [Tonypeng0824/hangzhou-zhongkao-advisor](https://github.com/Tonypeng0824/hangzhou-zhongkao-advisor) · ★0 · HTML — 杭州中考志愿填报
887. [Tonypeng0824/zhejiang-gaokao-advisor](https://github.com/Tonypeng0824/zhejiang-gaokao-advisor) · ★0 · HTML — 浙江高考选科与志愿填报智能辅助系统
888. [Tonypeng0824/zhejiang-gaokao-advisor-](https://github.com/Tonypeng0824/zhejiang-gaokao-advisor-) · ★0 · — — 浙江高考选科与志愿填报智能辅助系统
889. [TS-DE/college-application-process](https://github.com/TS-DE/college-application-process) · ★0 · Python — 高考志愿填报项目，侧重RAG与Agent的开发
890. [tsyzadvisorygroup/2020-address-book](https://github.com/tsyzadvisorygroup/2020-address-book) · ★0 · — — 记录2020年台山一中可以为学弟学妹们提供高考志愿咨询的学长学姐们的联系方式
891. [tu955/gaokao](https://github.com/tu955/gaokao) · ★0 · HTML — 高考专区智能体 - 志愿填报、估分定位、备考冲刺等
892. [tutu-wow/collegeentrance](https://github.com/tutu-wow/collegeentrance) · ★0 · — — 高考志愿查询平台 亮点：AI问答、Echarts图形化分析、规则式数据处理与决策算法、适配度评分算法、TopN 排序算法； 角色：用户、管理员；
893. [tuzhenfeng/jinbang.gaodun.com](https://github.com/tuzhenfeng/jinbang.gaodun.com) · ★0 · TypeScript — 高考填报志愿系统（PC端）
894. [tvwxhpg5cz-droid/qicheng-education](https://github.com/tvwxhpg5cz-droid/qicheng-education) · ★0 · TypeScript — 启成教育 | 升学规划 · 志愿填报 · 考研指导
895. [TYOUNG08/-](https://github.com/TYOUNG08/-) · ★0 · — — 高考报考
896. [tyy-sss/collegeApplication](https://github.com/tyy-sss/collegeApplication) · ★0 · Vue — 预科志愿填报项目
897. [urgen-J/gaokao-college-advisor](https://github.com/urgen-J/gaokao-college-advisor) · ★0 · TypeScript — 报考咨询助手
898. [userna9/gaokao-volunteer-system](https://github.com/userna9/gaokao-volunteer-system) · ★0 · Vue — 海峡志愿 · 高考志愿数据查询与规划
899. [Vickey-ViVi/college-entrance-voluntary-recommendation-system](https://github.com/Vickey-ViVi/college-entrance-voluntary-recommendation-system) · ★0 · Vue — 本系统采用B/S架构与前后端分离模式，前端基于Vue3构建单页应用界面，后端使用Spring Boot框架整合业务逻辑与数据访问，通过MyBatis与MySQL数据库进行高效交互。在推荐算法层面，基于PyTorch构建深度神经网络，对考生分数、位次…
900. [vio-let/gaokaoweb-master](https://github.com/vio-let/gaokaoweb-master) · ★0 · JavaScript — 基于LSTM的高考志愿辅助决策系统开发
901. [vivian-star-hub/gaokao-zhiyuan](https://github.com/vivian-star-hub/gaokao-zhiyuan) · ★0 · JavaScript — 山东高考志愿填报指导手册（2021-2025 真实数据）
902. [wanderingcaptain/Gaokao-agent](https://github.com/wanderingcaptain/Gaokao-agent) · ★0 · Python — 基于多智能体（Multi-Agent）架构的 AI 高考志愿规划系统，支持历年录取数据查询、院校与专业研究、冲稳保分析、个性化志愿方案生成及多轮调整。内置广东、辽宁、江苏三省近 15 万条录取记录，支持 DeepSeek V4、千问及本地模型。
903. [wanghb8848-sudo/psychic-palm-tree](https://github.com/wanghb8848-sudo/psychic-palm-tree) · ★0 · HTML — 高考志愿智能测评
904. [wangjie820712-sys/gaokao-volunteer](https://github.com/wangjie820712-sys/gaokao-volunteer) · ★0 · TypeScript — 给家长最清晰直观的结果，让学生轻松填报志愿，步入心仪学校
905. [wanglei323/gaokao-advisor](https://github.com/wanglei323/gaokao-advisor) · ★0 · HTML — 高考志愿填报助手
906. [wangsonglin0571/hz-zhongkao-2026](https://github.com/wangsonglin0571/hz-zhongkao-2026) · ★0 · HTML — 杭州2026中考志愿填报系统 · 十三中专属
907. [wanyanghku/zhiyuan-luopan](https://github.com/wanyanghku/zhiyuan-luopan) · ★0 · HTML — 志愿罗盘 · 高考志愿专属测评网页（陕西2026）
908. [WarmSunOVO/gaokao-recommend](https://github.com/WarmSunOVO/gaokao-recommend) · ★0 · JavaScript — 高考志愿推荐系统
909. [wby110392-afk/gaokao-advisor](https://github.com/wby110392-afk/gaokao-advisor) · ★0 · HTML — 高考志愿决策助手 · 河南物理类3900名
910. [weibao1314222-prog/crgk-tracker](https://github.com/weibao1314222-prog/crgk-tracker) · ★0 · JavaScript — 全国成人高考报考信息追踪
911. [WeiYi7190/easy-a](https://github.com/WeiYi7190/easy-a) · ★0 · JavaScript — EASY A 是一个即点即用的英语语境背词网站，提供考研英语与高考英语词本、艾宾浩斯复习计划、错题本和漫画记忆卡片。
912. [weiz98417-crypto/gaokao](https://github.com/weiz98417-crypto/gaokao) · ★0 · TypeScript — 高考志愿填报
913. [Welmak/-](https://github.com/Welmak/-) · ★0 · — — 高考AI志愿通
914. [Welmak/AI-zhiyuan-gaokao](https://github.com/Welmak/AI-zhiyuan-gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
915. [wenruxuan75-cyber/zhiyuan](https://github.com/wenruxuan75-cyber/zhiyuan) · ★0 · HTML — 高考志愿填报系统 - Spring Boot + MyBatis-Plus + Thymeleaf
916. [whmnoe4j/hoboguideofcee](https://github.com/whmnoe4j/hoboguideofcee) · ★0 · — — 江苏高考志愿填报指南
917. [whmnoe4j/zhiyuan](https://github.com/whmnoe4j/zhiyuan) · ★0 · HTML — 高考志愿
918. [whoshichenshuipi/zhiyuantianbao](https://github.com/whoshichenshuipi/zhiyuantianbao) · ★0 · Vue — 基于Flask的高校志愿填报系统
919. [wiku30/GaoKao](https://github.com/wiku30/GaoKao) · ★0 · HTML — 2016 Sogou intern: Gaokao admission score prediction
920. [WilliamLyu/duidui](https://github.com/WilliamLyu/duidui) · ★0 · — — 高考志愿填报参考系统
921. [Windyhhh/Gaokao-Score-Hive-DataWarehouse](https://github.com/Windyhhh/Gaokao-Score-Hive-DataWarehouse) · ★0 · HiveQL — 高考分数线数据仓库 — Apache Hive 星型模型 + OLAP 分析
922. [wisneycq/Juuuusperx](https://github.com/wisneycq/Juuuusperx) · ★0 · — — (APP version)高考志愿辅助填报系统 用户：高考考生（山东、江西、安徽三省，有待补充） 背景：为了更好地服务考生的志愿填报，为考生个性化推荐学校与专业，帮助其快速获得所需要的高校信息，为考生提供报考决策参考，开发此系统
923. [wjj317208/ZY](https://github.com/wjj317208/ZY) · ★0 · — — 志愿填报项目
924. [WJSGZZ/Zhiqu](https://github.com/WJSGZZ/Zhiqu) · ★0 · HTML — 知衢：面向高考、读研与求职的发展规划技能。问卷 + AI Agent，用官方数据算志愿表、比较读研路径和 offer。
925. [wkstudy/scoreshow](https://github.com/wkstudy/scoreshow) · ★0 · TypeScript — 山西985 2018-2020三年录取分数汇总
926. [wl16688/gaokao-zhiyuan](https://github.com/wl16688/gaokao-zhiyuan) · ★0 · Go — （作者未填写描述；仓库名指向高考主题，主要语言：Go）
927. [work399-human/ai-gaokao-teacher](https://github.com/work399-human/ai-gaokao-teacher) · ★0 · TypeScript — AI 高考学伴 — 简体中文 AI 高考学习辅助软件：AI 私人教师、智能错题本、学习计划、知识库、练习与模拟考试、学情分析
928. [wq7724/gaokao-springboot](https://github.com/wq7724/gaokao-springboot) · ★0 · — — 高考志愿填报系统后端
929. [wq7724/gaokao-vue](https://github.com/wq7724/gaokao-vue) · ★0 · — — 高考志愿填报辅助系统
930. [wql18902-ux/-skill](https://github.com/wql18902-ux/-skill) · ★0 · — — 高考志愿决策教练 Skill：不替你做决定，只帮你把学校、专业、城市和最差结果想清楚。
931. [wuhanze1223-cpu/Gaokao](https://github.com/wuhanze1223-cpu/Gaokao) · ★0 · Python — 专为黑龙江考生量身定制的报考神器
932. [wujianyu-type/ai-advisor-system](https://github.com/wujianyu-type/ai-advisor-system) · ★0 · Python — AI 高考志愿顾问 · 阳光高考数据自动化分析（Python）
933. [wuli2025/gaokaozhiyuan](https://github.com/wuli2025/gaokaozhiyuan) · ★0 · Vue — 市面上的高考志愿ai智能系统往往无法知道用户的全貌，也无法了解用户真正应该选择的专业是什么，甚至市面上几千块的志愿填报服务也不一定能够准确地得到最好的答案。我们的应用基于最好的ai知识库系统以及agent，以求职以及未来前途和个人的追求为导向…
934. [wulian-blink/gap-line](https://github.com/wulian-blink/gap-line) · ★0 · Kotlin — 高考各科分数换算 + 目标分数线差距追踪（Android / Kotlin / Compose）
935. [wuliwenjing/AHGK](https://github.com/wuliwenjing/AHGK) · ★0 · — — 安徽高考志愿推荐项目
936. [WWKKX2/Grade-Report-Tool](https://github.com/WWKKX2/Grade-Report-Tool) · ★0 · HTML — 一个面向新高一 / 高二 / 高三学生的成绩记录与分析小工具。支持「3+1+2」新高考选科组合，六科成绩录入、雷达图、趋势折线、单科/总分统计、院校层次参考（可自定义）。
937. [wxy507/gaokao-helper](https://github.com/wxy507/gaokao-helper) · ★0 · JavaScript — 高考志愿填报助手 - 智能推荐、完整本科专业目录、院校信息
938. [X-code888/gaokao-volunteer](https://github.com/X-code888/gaokao-volunteer) · ★0 · TypeScript — 高考志愿助手 · 江苏真实招生样本、冲稳保推荐、AI 志愿规划与报告、中文实录和本地复现
939. [xf686/Musk-x-Zhangxuefeng](https://github.com/xf686/Musk-x-Zhangxuefeng) · ★0 · — — AI时代的高考志愿————选择比努力更重要。 马斯克和张雪峰：一个懂时代,一个懂高考;一个负责格局,一个负责落地。帮你的高考选择提出意见。
940. [Xiangyang669/gaokao-audit](https://github.com/Xiangyang669/gaokao-audit) · ★0 · Python — 高考志愿方案审计器：找出志愿表里「依据对不上」的条目并给出证据 —— 附带回测的推荐生成。
941. [XianRenJia/zizhao](https://github.com/XianRenJia/zizhao) · ★0 · JavaScript — 这是自招手机助手项目,是关于高考前一些名牌大学自主招生所需的信息收录和查询网站的前端页面
942. [xiao222xian/fuyao-zhiyuan-platform](https://github.com/xiao222xian/fuyao-zhiyuan-platform) · ★0 · — — 扶摇志愿 Fuyao Zhiyuan｜中英文平台介绍、推荐算法与AI技术详解、多端架构及原创技术配图
943. [xiaobaii/GaoKaoZhiYuan](https://github.com/xiaobaii/GaoKaoZhiYuan) · ★0 · JavaScript — 浙江高考志愿填报系统
944. [xiaojunnling/gaokao-review-checkin](https://github.com/xiaojunnling/gaokao-review-checkin) · ★0 · JavaScript — 高考数学一轮复习进度打卡：89 个小节的听课 / 刷题 / 错题三态追踪、阶段计划、网课课表与每日打卡。纯静态、零依赖、可离线安装。
945. [xin-yi33/gaokao](https://github.com/xin-yi33/gaokao) · ★0 · Python — 高考志愿智能择校推荐系统 - Flask + MySQL + Vue
946. [xingaokao/exam](https://github.com/xingaokao/exam) · ★0 · — — 山东省高考志愿辅助决策系统
947. [xingzhe1243-sketch/shaanxi-gaokao-monitor](https://github.com/xingzhe1243-sketch/shaanxi-gaokao-monitor) · ★0 · Python — 陕西高考投档录取监控 - 云端多用户 Flask 监控系统，微信推送 + 邮件通知
948. [xiongxin-josie-del/qb-gaokao-h5](https://github.com/xiongxin-josie-del/qb-gaokao-h5) · ★0 · HTML — 如果可以重填一次志愿 - QQ浏览器AI高考通 Social H5
949. [xjk1020300/gaokao-volunteer](https://github.com/xjk1020300/gaokao-volunteer) · ★0 · HTML — 🎓 高考志愿填报助手 - 浙江2026·518分个性化院校专业推荐
950. [XN-289/gaokao-counseling-skill](https://github.com/XN-289/gaokao-counseling-skill) · ★0 · — — 高考志愿填报咨询助手。当用户提到高考志愿、志愿填报、选专业、选学校、录取规则、退档滑档、调剂、赋分制、专业清/分数清、 咨询侠、给考生做咨询、信息确认题包、咨询复盘时，使用此 skill。基于手段-目的分析法和六大根本矛盾…
951. [xuanchengz-sudo/gaokao-jiangxi-zhiyuan-skill](https://github.com/xuanchengz-sudo/gaokao-jiangxi-zhiyuan-skill) · ★0 · Python — Jiangxi Gaokao volunteer application and major-choice Codex skill
952. [xuankun-JACK/gk2026](https://github.com/xuankun-JACK/gk2026) · ★0 · HTML — 高考院校匹配工具 2026（江苏/浙江）
953. [xuxlyy/GaoKaoNews](https://github.com/xuxlyy/GaoKaoNews) · ★0 · — — 高考头条是一个为高考生及其家长提供及时、准确、全面的高考志愿填报资讯平台。通过聚合热点资讯、志愿填报攻略和专业推荐，帮助考生了解最新的高考政策、志愿填报技巧，减轻信息不对称问题，做出更合理的志愿选择。
954. [Xwangtie/zhiyuan](https://github.com/Xwangtie/zhiyuan) · ★0 · Python — 高考志愿填报系统 - 基于大模型的智能志愿推荐
955. [xxk125472-arch/-](https://github.com/xxk125472-arch/-) · ★0 · HTML — 高考志愿规划和未来职业规划
956. [xxl20020416/gaokao](https://github.com/xxl20020416/gaokao) · ★0 · — — 高考辅助填报系统
957. [xxl20020416/gaokao-x](https://github.com/xxl20020416/gaokao-x) · ★0 · Vue — 高考辅助填报2
958. [xxy2006-alt/gaokao-zhiyuan](https://github.com/xxy2006-alt/gaokao-zhiyuan) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
959. [xy040427-collab/zenpath](https://github.com/xy040427-collab/zenpath) · ★0 · Python — 择境 ZENPATH：基于领域 RAG 与规则推荐的高考志愿辅助系统
960. [Yang-chen-hong/Volunteer-Registration-Agent](https://github.com/Yang-chen-hong/Volunteer-Registration-Agent) · ★0 · TypeScript — This is an AI Agent that helps students complete Gaokao volunteer application. It analyzes scores, rankings and personal…
961. [yangbin09/xuefeng-agent](https://github.com/yangbin09/xuefeng-agent) · ★0 · Python — 雪峰 Agent — AI 高考志愿顾问：24 省录取数据库 + 位次引擎，浏览器打开即用
962. [yangnan929-wq/Gaokao-application-guide](https://github.com/yangnan929-wq/Gaokao-application-guide) · ★0 · HTML — 高考志愿填报
963. [yangzc2004-bit/gaokao-gansu](https://github.com/yangzc2004-bit/gaokao-gansu) · ★0 · Python — 甘肃新高考政策挖掘志愿推荐填报系统
964. [yaoqiang19771220/zhiyuantong](https://github.com/yaoqiang19771220/zhiyuantong) · ★0 · JavaScript — 智愿通——通志愿、通未来。用智能科技，让志愿填报通达顺畅，通向美好未来
965. [YaozhengS/Colorblind-Students-in-Gaokao](https://github.com/YaozhengS/Colorblind-Students-in-Gaokao) · ★0 · HTML — This is a visual essay that illustrates the barriers faced by colorblind students in Gaokao, the college admission system in…
966. [ydo625/zhinan](https://github.com/ydo625/zhinan) · ★0 · HTML — 《高中生毕业指南》——一份为高考后准大学生打造的完整生存手册，以响应式网页形式呈现，涵盖暑假规划、报考策略、入学准备及大学生活避坑全攻略。
967. [yeyuanhuais/university](https://github.com/yeyuanhuais/university) · ★0 · HTML — # 集美大学各省录取分数分析(学号尾数为2，3同学完成) # 分析文件‘集美大学各省录取分数.xlsx’，完成： # 1）集美大学2015-2018年间不同省份在本一批的平均分数，柱状图展示排名前10的省份， # 2）分析福建省这3年各批次成绩情况…
968. [Yeyuqing-Banyan/gaokaozhiyuan](https://github.com/Yeyuqing-Banyan/gaokaozhiyuan) · ★0 · — — 高考志愿推荐系统库
969. [yibinpro/yibinpro.github.io](https://github.com/yibinpro/yibinpro.github.io) · ★0 · HTML — 高考志愿推荐系统 - 手机版
970. [YichangLi16/sunshine-gaokao](https://github.com/YichangLi16/sunshine-gaokao) · ★0 · JavaScript — 阳光高考志愿智能填报系统 · 辽宁 · Web、Java 后端与原生 Android 客户端
971. [yidianyiedu/-](https://github.com/yidianyiedu/-) · ★0 · — — 毅点一教育：教育咨询、数据分析志愿填报、中小学培训
972. [yin-yishan/ai-volunteer-agent](https://github.com/yin-yishan/ai-volunteer-agent) · ★0 · HTML — 基于LangChain4j + RAG搭建AI志愿填报智能体
973. [yin-zhaozhao/fill-in-system](https://github.com/yin-zhaozhao/fill-in-system) · ★0 · — — 志愿填报辅助系统
974. [yinqy0808/gaokaozhiyuan](https://github.com/yinqy0808/gaokaozhiyuan) · ★0 · HTML — 高考志愿填报平台前端页面
975. [YishuaiGeng/gaokao-volunteer-skills](https://github.com/YishuaiGeng/gaokao-volunteer-skills) · ★0 · — — 一个面向中国高考志愿填报场景的 AI Skill：根据省份、分数/位次、物理组/历史组、选科和兴趣偏好，生成正式、可复核的志愿填报分析报告。
976. [yizhipao023-stack/spring-exam-selector](https://github.com/yizhipao023-stack/spring-exam-selector) · ★0 · HTML — 春季高考填写志愿模拟器
977. [ymhyd/bs053A](https://github.com/ymhyd/bs053A) · ★0 · — — bs053A高考志愿填报系统
978. [ymhyd/springbootA154](https://github.com/ymhyd/springbootA154) · ★0 · — — 高考志愿填报辅助系统
979. [ymhyd/springbootA333](https://github.com/ymhyd/springbootA333) · ★0 · — — springbootA333研究生志愿填报辅助系统
980. [ymhyd/springbootA564D](https://github.com/ymhyd/springbootA564D) · ★0 · — — 贵州志愿填报推荐系统
981. [ymhyd/springbootA598D](https://github.com/ymhyd/springbootA598D) · ★0 · — — springbootA598D高考志愿填报系统
982. [yolostarism/-college_entrance_exam_score](https://github.com/yolostarism/-college_entrance_exam_score) · ★0 · Python — 爬取内蒙古高校专业分数线，并且整理到Excel中。更改URL即可爬取别的地区的高考专业分数线。
983. [youxiaoshuai001/gaokao-mvp](https://github.com/youxiaoshuai001/gaokao-mvp) · ★0 · Python — 山东美术高考志愿推荐系统
984. [youzhajun/college-enrollment-guide-admin](https://github.com/youzhajun/college-enrollment-guide-admin) · ★0 · Vue — 高考志愿填报辅助系统-管理后台
985. [yueheng-li/-Skill](https://github.com/yueheng-li/-Skill) · ★0 · — — 帮助高考志愿给出一个报考建议
986. [yuexi0616/langchain4j-volunteer-consultant](https://github.com/yuexi0616/langchain4j-volunteer-consultant) · ★0 · Java — Spring Boot + LangChain4j 实现的高考志愿填报 AI 顾问，支持流式对话、Redis 记忆、Redis RAG、工具调用和联网搜索。
987. [yufan2116/gaokao-admission-crawler](https://github.com/yufan2116/gaokao-admission-crawler) · ★0 · Python — 国内高校各系招生分数线采集与整理工具（多省插件架构）
988. [yuhaozhao531-oss/gaokao-direction](https://github.com/yuhaozhao531-oss/gaokao-direction) · ★0 · HTML — AI志愿方向探索工具 - 高考后/大一新生方向分析
989. [Yunins/gaokaoapp](https://github.com/Yunins/gaokaoapp) · ★0 · — — 记录填报帮完善进度
990. [yusheng266186-beep/nanming](https://github.com/yusheng266186-beep/nanming) · ★0 · TypeScript — 结合真实历年招生数据与谈心线索，帮助高中生探索院校、专业和高考目标。
991. [yusheng266186-beep/sichuan-gaokao-2026](https://github.com/yusheng266186-beep/sichuan-gaokao-2026) · ★0 · JavaScript — 按院校专业组、分数与位次筛选四川高考志愿数据，辅助整理冲稳保候选。
992. [yuwangjuan1/qingxuan](https://github.com/yuwangjuan1/qingxuan) · ★0 · TypeScript — 高考志愿决策平台：不预测分数线，只教你怎么选。学校卡片、专业祛魅、择校工具与家庭调解，三位 AI 顾问（策略/专业/家庭）陪家长和考生把志愿填到全票通过 | A gaokao decision platform that teaches you HOW…
993. [yuwxing/gaokao-tool](https://github.com/yuwxing/gaokao-tool) · ★0 · HTML — 高考志愿冲稳保位次换算工具
994. [Ywjnb-web/yanzhi-kaoyan-app](https://github.com/Ywjnb-web/yanzhi-kaoyan-app) · ★0 · JavaScript — 考研择校志愿填报：uni-app x 小程序端（UTS/TS/pnpm/Tailwind4）+ 产品 PRD + 后端接口契约（DDD+MVC, PostgreSQL）
995. [YZZHA/zhangxuefeng-gaokao](https://github.com/YZZHA/zhangxuefeng-gaokao) · ★0 · Python — 基于张雪峰skills的高考志愿智能填报agent
996. [Z-gift1/yunnan-college-tool](https://github.com/Z-gift1/yunnan-college-tool) · ★0 · JavaScript — 云南省高考志愿填报智能分析工具
997. [z4idea/CEEAPS](https://github.com/z4idea/CEEAPS) · ★0 · Java — 高考志愿选择器
998. [ZamJrshn/langchain4_javaAI](https://github.com/ZamJrshn/langchain4_javaAI) · ★0 · HTML — 志愿填报系统
999. [ZamJrshn/langchain4j--](https://github.com/ZamJrshn/langchain4j--) · ★0 · — — langchain4j-志愿填报系统
1000. [zangchenhan/gaokao-bulu-system](https://github.com/zangchenhan/gaokao-bulu-system) · ★0 · Vue — 高考补录志愿系统
1001. [ZCC1258/gaokao-planner](https://github.com/ZCC1258/gaokao-planner) · ★0 · HTML — 高考志愿规划工具
1002. [zeallllllll/gaokao_zhiyuan](https://github.com/zeallllllll/gaokao_zhiyuan) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1003. [zeguangzhang/app-edu](https://github.com/zeguangzhang/app-edu) · ★0 · Vue — 高考报考前端
1004. [zeze-data/gaokaozhiyuan-assistant](https://github.com/zeze-data/gaokaozhiyuan-assistant) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1005. [zhanghaifeng2020/china-gaokao-720k-sim](https://github.com/zhanghaifeng2020/china-gaokao-720k-sim) · ★0 · — — AI模拟72万个中国孩子从出生到高考：144种成长算法交互自测、单孩0-18岁人生推演、全国统一录取线大洗牌与浏览器本地平行世界沙盒 (
1006. [zhangshipeng-omg/gaokaozhiyuan_agent](https://github.com/zhangshipeng-omg/gaokaozhiyuan_agent) · ★0 · — — 高考agent-一站式服务
1007. [zhangxiaoyang/gaokao](https://github.com/zhangxiaoyang/gaokao) · ★0 · Python — 🌹来，报一个志愿
1008. [zhangxiaozeng/yn-gaokao](https://github.com/zhangxiaozeng/yn-gaokao) · ★0 · HTML — 云南高考志愿填报 - 各地州家长群落地页
1009. [zhangyuhong516/Beingdouxing](https://github.com/zhangyuhong516/Beingdouxing) · ★0 · JavaScript — 这是一个高考智能填报系统
1010. [zhanzhipengzzp/gaokao-review](https://github.com/zhanzhipengzzp/gaokao-review) · ★0 · HTML — 这是一篇一个高考失利的学生的防止报志愿的时候再次失利的小建议
1011. [zhengcaiqian/zhengcaiqian-gaokao-zhiyuan](https://github.com/zhengcaiqian/zhengcaiqian-gaokao-zhiyuan) · ★0 · — — 郑才千高考志愿填报 skill：先查真实位次和分数线，再给冲稳保清单和有依据的判断
1012. [zhiyuanyuan225/2024gaokaoloser](https://github.com/zhiyuanyuan225/2024gaokaoloser) · ★0 · — — This is my miserable memories about 2024 college entrance examination
1013. [zhoupeng123-max/english-learning](https://github.com/zhoupeng123-max/english-learning) · ★0 · — — 本仓库用于记录个人英语学习历程，包括学习计划、学习进度、笔记与阶段总结等。起点：高考英语78分，大学英语四级464分。以英语能力提升为主线，兼顾考研备考，并为未来可能的雅思考试及工作中的英语应用打下基础。
1014. [zhoushuaiqi10/gaokao-zhiyuan](https://github.com/zhoushuaiqi10/gaokao-zhiyuan) · ★0 · HTML — 用做中国高考学生志愿填报系统
1015. [zhouwenming498-commits/zhiyuan-landing](https://github.com/zhouwenming498-commits/zhiyuan-landing) · ★0 · HTML — 高考志愿填报落地页
1016. [ZhouXuan-Yu/XuufengAgent](https://github.com/ZhouXuan-Yu/XuufengAgent) · ★0 · HTML — 用于高考报考咨询等问题解答
1017. [zhuojizheng/-](https://github.com/zhuojizheng/-) · ★0 · — — 一个帮你填报浙江高考志愿填报的网页
1018. [zhy715/gaokao](https://github.com/zhy715/gaokao) · ★0 · Python — 一个高考志愿填报系统
1019. [zify9000/gaokao-360To3](https://github.com/zify9000/gaokao-360To3) · ★0 · — — 高考志愿填报助手 · Claude Code Skill —— 从360行中挑出3个最适合你的方向。基于2026年权威就业数据 + 五维度加权评分，结构化对话精准匹配。
1020. [Zing22/Checker](https://github.com/Zing22/Checker) · ★0 · Python — 查询高考录取小助手 Checker！
1021. [zixiangqiu9-sketch/jingzhunjiaoyu](https://github.com/zixiangqiu9-sketch/jingzhunjiaoyu) · ★0 · HTML — 精准教育 · 高考志愿考生信息采集
1022. [zjk-ZJK1/zjk-ZJK1.github.io](https://github.com/zjk-ZJK1/zjk-ZJK1.github.io) · ★0 · HTML — 高考志愿设计
1023. [zoeee77/xueAgent](https://github.com/zoeee77/xueAgent) · ★0 · Python — 一个Vibecodeing小玩意，根据张雪峰.skill一步一步进化成多Agent的高考志愿推荐系统
1024. [zongsi-student07/gewu-wuhuasheng](https://github.com/zongsi-student07/gewu-wuhuasheng) · ★0 · JavaScript — 格物计划 · 物化生高考学习台：21 个知识模块、30 道原创练习、42 张回忆卡。
1025. [zqjy0109-sudo/gaokaozhangcanmou-demo](https://github.com/zqjy0109-sudo/gaokaozhangcanmou-demo) · ★0 · HTML — 高考志愿填报
1026. [zw493/new_start](https://github.com/zw493/new_start) · ★0 · — — 启点志愿填报
1027. [zxwfj/zhangxuefeng-aigaokao](https://github.com/zxwfj/zhangxuefeng-aigaokao) · ★0 · — — 基于 RAG（检索增强生成）架构的高考志愿填报咨询平台，模拟张雪峰风格提供专业、接地气的升学指导。 核心能力 智能路由：自动识别问题类型（院校/专业/政策/分数/家庭），精准匹配知识库 向量检索：Qdrant + Embedding 实现高效语义搜索…
1028. [zxy110106-ops/gaokao_ai_asking](https://github.com/zxy110106-ops/gaokao_ai_asking) · ★0 · Python — 张雪峰智能志愿百科 - 百科问答+职业测评+百度AI
1029. [zxy4ever/cqzk](https://github.com/zxy4ever/cqzk) · ★0 · C — 一款根据研究生姓名和准考证号批量查询初试成绩的工具，仅适用于在全国研究生入学考试中报考重庆地区高校研究生的考生。
1030. [zy4828/zhangxuefeng-skill](https://github.com/zy4828/zhangxuefeng-skill) · ★0 · — — 张雪峰.skill — 张雪峰的认知操作系统。高考志愿/考研/职业规划的实战思维框架。由女娲.skill生成。
1031. [zzw60/zzw](https://github.com/zzw60/zzw) · ★0 · — — 高考志愿填报系统

## 2. 真题试卷 / 题库 / 备考资料

1. [deekur/gaokaomath](https://github.com/deekur/gaokaomath) · ★2176 · TeX — 1952–2026 年历年高考数学真题汇编（TeX 排版）
2. [Turing-Project/EssayTopicPredictV2](https://github.com/Turing-Project/EssayTopicPredictV2) · ★559 · Jupyter Notebook — 高考作文题目预测模型 v1.0
3. [deekur/gaokaophysics](https://github.com/deekur/gaokaophysics) · ★240 · — — 1952–2026 年历年高考物理真题汇编
4. [shaodongtang/gaokao_exam](https://github.com/shaodongtang/gaokao_exam) · ★91 · TeX — 高考试卷 LaTeX 排版模板
5. [mikigo/english-chinese-words](https://github.com/mikigo/english-chinese-words) · ★78 · Python — 精心制作Web版免费学单词：小学 | 初中 | 高中 | 中考 | 高考 | 四级 | 六级 | 考研 | 专四 | 专八 | 雅思 | 托福 | SAT | GMAT | TOEFL | GRE | 商务英语 | Ogden`s Basic English
6. [YLXDXX/gaokao-physics-archive](https://github.com/YLXDXX/gaokao-physics-archive) · ★59 · TeX — 高考物理真题 LaTeX 档案库
7. [CrazyBoyM/birdNav](https://github.com/CrazyBoyM/birdNav) · ★52 · TypeScript — 高考暑假 - 大一上期间练习项目，一个用纯React + TypeScript编写的浏览器首页，仿MacOS UI风格。
8. [HK-SHAO/Gaokao-Study-Materials](https://github.com/HK-SHAO/Gaokao-Study-Materials) · ★49 · — — 高中阶段学习资料与高考备考资料整理
9. [MrSUhj/ocr](https://github.com/MrSUhj/ocr) · ★45 · Python — 英文手写体识别，如输入数据为手写英语作文扫描图片，经过模型给出该篇作文的文本形式。技术：OCR技术。应用场景：a) 高考等应试教育英语作文电子阅卷 ；b) 英文手写电子笔记的上传
10. [pluto0x0/word3500](https://github.com/pluto0x0/word3500) · ★43 · PHP — 高考英语词汇3500
11. [qingshuo/China-Gaokao-Papers-Collection](https://github.com/qingshuo/China-Gaokao-Papers-Collection) · ★41 · Python — 中国高考试卷资料库
12. [ajsadhotmail/2024-China-Gaokao-Math](https://github.com/ajsadhotmail/2024-China-Gaokao-Math) · ★22 · TeX — The repository includes the math paper of Chinese National College Entrance Exam (Gaokao). 本仓库包含了中国2024年高考的数学试卷 (新高考I卷).
13. [sunniejs/javascript-question](https://github.com/sunniejs/javascript-question) · ★22 · — — 前端面试题 | Javascript 题 | CSS 题 | 前端届的3年高考5年模拟
14. [daligao/gaokao-tools](https://github.com/daligao/gaokao-tools) · ★19 · HTML — 🎓 免费高考备考工具箱 · Free offline exam prep tools for Chinese college entrance exam · 英语/数学/物理/生物/化学/语文 全科覆盖
15. [hbxt008/SmartGaokaoPastPapers](https://github.com/hbxt008/SmartGaokaoPastPapers) · ★19 · — — 高考真题库系统
16. [clover-tree/gaokao-poetry](https://github.com/clover-tree/gaokao-poetry) · ★16 · HTML — 高考语文必背 60 篇古诗文 JSON 数据
17. [happycola233/ETS-Answer-Parser](https://github.com/happycola233/ETS-Answer-Parser) · ★15 · Python — 一个专门为上海高考听说测试（讯飞E听说）设计的答案解析程序
18. [Zaxaerith/GaokaoENG](https://github.com/Zaxaerith/GaokaoENG) · ★15 · — — 历年高考英语真题整理
19. [Bopang459/11408](https://github.com/Bopang459/11408) · ★13 · — — 欢迎来到本仓库！这个仓库旨在为准备考研的同学们提供数学一、英语一以及408专业课的学习资源和复习资料。无论你是刚开始复习还是即将迎接考试，这里都有你需要的知识和工具。 内容概述 数学一 资料包括：历年真题、模拟题、复习笔记、公式总结等。…
20. [jsliweijun/40-essays](https://github.com/jsliweijun/40-essays) · ★11 · — — 40篇英语短文搞定高考3500个单词
21. [justyx404/llm_gaokao](https://github.com/justyx404/llm_gaokao) · ★11 · Python — Curious whether LLMs can ace the Chinese college entrance exam 高考
22. [VincentZyuApps/gaokaomath-typst-page](https://github.com/VincentZyuApps/gaokaomath-typst-page) · ★11 · Typst — 🎓 基于 Typst 与 VitePress 的 历年大陆全国高考数学真题现代排版与沉浸式在线题库 🚀
23. [1wri/Examination](https://github.com/1wri/Examination) · ★10 · — — 最新高考真题 历年高考真题 全国卷地方卷9科含解析
24. [AFObject/MathPaper](https://github.com/AFObject/MathPaper) · ★10 · JavaScript — 📐 MathPaper - 基于 HTML/KaTeX 的仿高考数学试卷排版系统
25. [Ccccr231/study-materials](https://github.com/Ccccr231/study-materials) · ★10 · — — 学习资料 | 2026届高考复习试卷与答案：语文、数学、英语、物理、化学五科，含长郡中学/湖南师大附中/雅礼中学/长沙市一中/Z20名校联盟及广东、深圳、济宁模考。版权归原作者与出版方所有。Study materials for personal…
26. [LightYourJourney/gaokao-math-latex](https://github.com/LightYourJourney/gaokao-math-latex) · ★10 · TeX — 1952–2026 年高考数学真题 LaTeX 题库：Markdown 源、四版本排版、TikZ 重绘题图
27. [Frigus27/cnexam-math](https://github.com/Frigus27/cnexam-math) · ★9 · TeX — 一个latex库，可供制作类似于高考的数学试卷
28. [LazuliKao/brochure-of-vocabularies](https://github.com/LazuliKao/brochure-of-vocabularies) · ★9 · Visual Basic .NET — 词汇手册（高考3500词汇）
29. [marsmarcin/gao_kao_math](https://github.com/marsmarcin/gao_kao_math) · ★8 · Objective-C++ — 高考数学学习资料
30. [huangnaisheng/zikao-exam-solutions](https://github.com/huangnaisheng/zikao-exam-solutions) · ★7 · — — 自学考试（自考）历年真题逐题解析 · 00023 高等数学（工本）已收录 6 套（2023.10-2026.04），含「题号×变式」槽位对照、考点分布与易错提醒
31. [pubsite/TechYesSite](https://github.com/pubsite/TechYesSite) · ★7 · CSS — 野生技协：内含导航、考试时钟、高考倒计时等工具
32. [WangHaonie/PlainCEETimer](https://github.com/WangHaonie/PlainCEETimer) · ★7 · C# — ⏲️一个纯粹的高考倒计时, 适用于 Windows 平台, 支持添加多个考试以及自定义考试名称和日期等.
33. [yulaoshizuikeai/Physics-Note](https://github.com/yulaoshizuikeai/Physics-Note) · ★7 · Vue — 基于人教版高中物理教材的全套知识架构体系与笔记，融合可汗学院直观思维与高考物理模型，基于 Chemistry-Note 架构定制。
34. [Zaxaerith/GaokaoCHN](https://github.com/Zaxaerith/GaokaoCHN) · ★7 · — — 历年高考语文真题整理
35. [chocolate-bot/gaokao-materials](https://github.com/chocolate-bot/gaokao-materials) · ★6 · HTML — 高考作文素材库 - 来自《人民日报》的每日精选
36. [Hydr0pon1c/Qwen3.5_GAOKAO_Essay_Finetuned](https://github.com/Hydr0pon1c/Qwen3.5_GAOKAO_Essay_Finetuned) · ★6 · Python — Qwen3.5-4B & 9B 上海高考语文作文任务微调版
37. [Leowly/math](https://github.com/Leowly/math) · ★6 · HTML — 高考数学笔记&答题技巧
38. [chenghuaning/Gaokao_Chemistry](https://github.com/chenghuaning/Gaokao_Chemistry) · ★5 · — — 高考化学资料个人整合|Gaokao_Chemistry
39. [criwits/gaokao-writing-materials](https://github.com/criwits/gaokao-writing-materials) · ★5 · TeX — 高考作文素材分类整理（LaTeX版）
40. [likaku/gaokao-math-quant](https://github.com/likaku/gaokao-math-quant) · ★5 · Python — 高考数学真题量化回测引擎
41. [mianjizi/calculus](https://github.com/mianjizi/calculus) · ★5 · HTML — 同济《高等数学》上册第 1–4 章：期中自测四套卷（含历年真题）+ 29 考点复习讲义（原理/名师方法/例题），题库 JSON + 生成脚本 + sympy 复算校验
42. [molang163/gaokao-ja-wordfreq](https://github.com/molang163/gaokao-ja-wordfreq) · ★5 · — — 高考日语真题派生词频库与 GitHub Pages 浏览器
43. [OpenNCEE/OpenNCEE](https://github.com/OpenNCEE/OpenNCEE) · ★5 · — — 📚🚀 Reduce the involution, Study better and efficiently.
44. [qaz20011230/MathGaokao](https://github.com/qaz20011230/MathGaokao) · ★5 · Python — 高考数学试题档案馆 1905-2025
45. [xiaoxinxin-Zn/GaokaoPoetryPlugin](https://github.com/xiaoxinxin-Zn/GaokaoPoetryPlugin) · ★5 · C# — 一个为ClassIsland制作的轮播显示高考古诗文的小插件
46. [biabwish/gaokao-papers-index](https://github.com/biabwish/gaokao-papers-index) · ★4 · Python — 中国高考试卷多维索引.纯Vibe的仓库,部分试题来源不同,不可避免存在水印等情况
47. [ChenYanyuChaoshuai/CCEE](https://github.com/ChenYanyuChaoshuai/CCEE) · ★4 · GDScript — CCEE（Chinese College Entrance Examination，即中国高考）是一款独立游戏，由我和宁一两人在一周内完成开发。讲述一个高中生在接受体制教育塑造的同时，探寻自我与世界的故事。游戏融合日程模拟与对话，各任务线相互竞争…
48. [iamsotedous/Multi-platform-College-Entrance-Examination-Volunteer-Prediction-System](https://github.com/iamsotedous/Multi-platform-College-Entrance-Examination-Volunteer-Prediction-System) · ★4 · — — Research on multi-platform college entrance examination volunteer prediction system
49. [Icather/recitation-tool](https://github.com/Icather/recitation-tool) · ★4 · JavaScript — 文言文背诵自测练习网站。针对上海高考特别优化。
50. [jackyjinjing/gaokao_exam](https://github.com/jackyjinjing/gaokao_exam) · ★4 · — — gaokao exam
51. [lixiuyuanan/IdleRead](https://github.com/lixiuyuanan/IdleRead) · ★4 · JavaScript — 闲读 IdleRead：开源 Android 英语分级阅读器。按中考/高考/四六级/考研分档，点词即查、逐句朗读、原句复习，用阅读积累四六级词汇；离线可读、无需登录，数据存本机。
52. [Talorcat/English-writing-master](https://github.com/Talorcat/English-writing-master) · ★4 · — — 这是我的第一个项目，英语写作技能，针对于中国大学生英语平时写作，iwrite写作查重，可以有高考英语100分，120分，140分和四六级及格分和高分的要求，使用时要标注好你要的题目和具体作文水平。此外，本技能不保证查重率符合要求，受模型和具体要求的影响…
53. [theGu218/CET-6-Folio](https://github.com/theGu218/CET-6-Folio) · ★4 · Python — 🎓 CET-6-Folio｜ 一款专为大学英语六级备考打造的本地学习软件，集高频词汇、间隔记忆、历年真题、错题强化与学习统计于一体。基于 Vue 3 + FastAPI 构建，支持离线使用，无需注册
54. [34426/gaokao](https://github.com/34426/gaokao) · ★3 · — — 历年高考真题2026年全国历年高考真题新高考试卷试题语文数学英语物理化学生物政治历史地理全国卷甲卷乙卷电子版真题卷1卷2卷3卷电子版2027年
55. [baimaolv-cloud/zhejiang-gaokao-physics-knowledge-graph](https://github.com/baimaolv-cloud/zhejiang-gaokao-physics-knowledge-graph) · ★3 · HTML — 浙江新高考物理知识图谱（多版本交付）：27考点·123细分·27真题·25动态演示
56. [bhxcvb/yuhuan](https://github.com/bhxcvb/yuhuan) · ★3 · HTML — 语欢 · 专注英语语法的离线刷题 App：1670 题 / 14 套真题 / 51 个语法点，间隔复习 + 错因标记 + 真题索引。单文件网页，可打包 APK。
57. [chenqiwei123/LookUp](https://github.com/chenqiwei123/LookUp) · ★3 · — — 全国各地区历年高考真题、历年考研真题、专业知识面试总结+
58. [molang163/plasmoid-gaokao-countdown](https://github.com/molang163/plasmoid-gaokao-countdown) · ★3 · QML — 适用于 KDE 桌面环境的最佳高考倒计时小组件。A KDE Plasma 6 Plasmoid widget showing a countdown timer specifically for the Gaokao (Chinese National…
59. [rikka060921/After-the-Final-Bell](https://github.com/rikka060921/After-the-Final-Bell) · ★3 · TypeScript — 《After the Final Bell（晚自习之后）》是一部以河南县城重点高中为舞台的青春恋爱视觉小说。距离一模只剩二十一天，试卷、排名、家长期望与无休止的晚自习，几乎填满了高三生活。只有放学铃响后的十分钟，才真正属于你和周棠。你们可以交换错题…
60. [wole278/gaokaomath](https://github.com/wole278/gaokaomath) · ★3 · — — 1991-2026 高考数学真题题库
61. [wpc725562-dotcom/darling016123](https://github.com/wpc725562-dotcom/darling016123) · ★3 · Python — 全科学习笔记库：四科笔记+真题+模拟卷，VitePress 站点 + Obsidian 同步
62. [xuxuezhou/physics-in-motion](https://github.com/xuxuezhou/physics-in-motion) · ★3 · TypeScript — 物理动起来:确定性物理内核 + 交互式教学案例 + 浙江高考真题可视化
63. [Yuer6327/english-writing-assistant](https://github.com/Yuer6327/english-writing-assistant) · ★3 · JavaScript — 小C — 英语写作助手：上海高考英语作文批改与多稿打磨（专为自己提升用）。小C，小思（Si）的同族元素——C 代表碳元素，人类最早用于写作的工具之一。
64. [zhuying66/Gaokao688](https://github.com/zhuying66/Gaokao688) · ★3 · — — 这是一个高考英语688高频词汇的json文件，可以导入到支持json导入的地方。This is a JSON file containing 688 high-frequency vocabulary words for the College…
65. [ZXPABC/English-learn-web](https://github.com/ZXPABC/English-learn-web) · ★3 · Python — 这是一个学习英语的一个小型网站，其中包含听力，单词记忆，句子的翻译，适合高考四六级辅助，这里具有本地部署的源代码，当然为了方便大家，我这里有已经发布好的，大家直接连接这个ip就行了。/This is a small website for…
66. [34chi/Mobile-College-Entrance-Examination-Reverse](https://github.com/34chi/Mobile-College-Entrance-Examination-Reverse) · ★2 · Python — 掌上高考js，py加密源码
67. [aiguoran/gaokao-math-questions](https://github.com/aiguoran/gaokao-math-questions) · ★2 · JavaScript — 高考数学题库项目
68. [daligao/gaokao-2026-english-exam](https://github.com/daligao/gaokao-2026-english-exam) · ★2 · HTML — The real 2026 China Gaokao English reading section — interactive, no login, instant scoring
69. [goose1018/physicspath-exam-library](https://github.com/goose1018/physicspath-exam-library) · ★2 · HTML — PhysicsPath 高考物理真题动画讲义 · 2017-2025
70. [Halienzo/ningyuyu-sound-garden](https://github.com/Halienzo/ningyuyu-sound-garden) · ★2 · HTML — 宁鱼鱼的声音花园 - 高考英语听力训练系统 (2016-2025真题)
71. [holdthe-fAIth/yishu-review](https://github.com/holdthe-fAIth/yishu-review) · ★2 · JavaScript — 一数复习 · 高中数学知识体系复习进度本（PWA + Android APK，点知识点跳 B站 App、学习日历、内容更新）
72. [jarvisgoog7-design/-](https://github.com/jarvisgoog7-design/-) · ★2 · — — 高考真题、高联真题、数学奥利匹克真题
73. [jhsudev/gaokao-physics-3d](https://github.com/jhsudev/gaokao-physics-3d) · ★2 · JavaScript — 杨氏双缝干涉 3D 交互实验（Three.js + MIT），开源自题眼物理 gaokao123.top，附 27 个高中物理 3D 模型与历年高考无水印真题索引。
74. [Jimmy-Library/Jimmy-Vocabulary](https://github.com/Jimmy-Library/Jimmy-Vocabulary) · ★2 · TypeScript — 墨墨背单词导出词库 - 考研/四六级/雅思/高考词汇大全 (forked from busiyiworld/maimemo-export)
75. [Kiprey/ExamCountTime](https://github.com/Kiprey/ExamCountTime) · ★2 · C++ — 高中时用Qt实现的高考倒计时
76. [luozong206-beep/gaokao-physics-workbench](https://github.com/luozong206-beep/gaokao-physics-workbench) · ★2 · Kotlin — 全离线高考物理原生 Android 复习工作台（Kotlin + Jetpack Compose）：6册知识树与130张教材级SVG图解 / 1174道真题模拟题库 / KaTeX离线公式 / 端侧ONNX拍题OCR / 27项交互物理实验室
77. [NothAmor/CollegeEntranceExaminationPredict](https://github.com/NothAmor/CollegeEntranceExaminationPredict) · ★2 · CSS — 佳木斯大学(JMSU)计科python大作业：使用Django完成对高考一分一段表的爬取，并统计近5年分数和排名情况，对任意给定分数预测当前所在年排名。
78. [PepperinoHu/gaokao_mcq_answering](https://github.com/PepperinoHu/gaokao_mcq_answering) · ★2 · Jupyter Notebook — Answering multiple choice questions from Gaokao English exams with transformer Huggingface model and more. Course project for…
79. [Q1y1ng/gaokao-tuji](https://github.com/Q1y1ng/gaokao-tuji) · ★2 · — — 高考突击｜语文/数学/英语/物理/化学/地理 六科考前突击手册合集，考前30天快速回顾
80. [shengleifeng/Skill_Examination_System](https://github.com/shengleifeng/Skill_Examination_System) · ★2 · TeX — The system can be used in the digital media skills test of vocational education college entrance examination for vocational…
81. [The-time-forever/College-Entrance-Examination-physics-simulations](https://github.com/The-time-forever/College-Entrance-Examination-physics-simulations) · ★2 · TypeScript — 面向高考物理题型的仿真与可视化资源库：按题型/题目整理可运行的仿真文件，支持参数可调与结果复现，输出轨迹/动画与关键物理量曲线，并附简要建模说明。适用于学习、教学与验证解题思路。
82. [UPC0527/-085704-](https://github.com/UPC0527/-085704-) · ★2 · — — 本GitHub仓库专为中国石油大学(华东)085704测绘工程专业考研学子打造，致力于提供全面、免费且开源的备考资源。无论是历年真题、详细解析，还是复习笔记、核心知识点总结，这里都能满足你的需求。我们旨在帮助考生高效备考，轻松应对考研挑战。
83. [Vieww/jiqvaoya.github.io](https://github.com/Vieww/jiqvaoya.github.io) · ★2 · — — 佶屈聱牙生成器，灵感来源于浙江一考生满分高考作文，以其作文为模板替换逼格较高的关键词
84. [wangluodandan/dancer_1](https://github.com/wangluodandan/dancer_1) · ★2 · JavaScript — 高考美术生培训小程序；理论知识：通过在线学习理论课程，包括艺术史、绘画技巧、色彩理论、构图原理等。 技能提升：分为素描、色彩、速写等不同类型的课程，提供教学视频、图文解析及练习题。 名师讲解：邀请专业的美术培训老师录制视频或进行直播讲解…
85. [WhaleFell/GK3500EnglishWord](https://github.com/WhaleFell/GK3500EnglishWord) · ★2 · — — Chinese new college entrance Examination English 3500 vocabulary grading shorthand. 中国新高考英语3500词汇分级速记字典
86. [Wtrwx/College-entrance-examination-English](https://github.com/Wtrwx/College-entrance-examination-English) · ★2 · — — 中国高考英语
87. [XianFeiXia/sc-jiaoyu-gongji](https://github.com/XianFeiXia/sc-jiaoyu-gongji) · ★2 · JavaScript — 四川教师公招《教育公共基础》历年真题(2014-2026)刷题系统：题组合并/高频考点/错题本/艾宾浩斯复习
88. [xianyunyh/mpvue_gaokao](https://github.com/xianyunyh/mpvue_gaokao) · ★2 · CSS — 使用mpvue写的一个微信小程序。具体效果可以搜索历年高考查分
89. [xihong-m/gaokao-math](https://github.com/xihong-m/gaokao-math) · ★2 · — — 收录新高考以来历年真题试卷
90. [xingmengchen888-gif/citu-3500words](https://github.com/xingmengchen888-gif/citu-3500words) · ★2 · Python — 词途3500高考单词背诵器
91. [XuanheGuo/ProofArena](https://github.com/XuanheGuo/ProofArena) · ★2 · TypeScript — 高中数学解法竞技场：比较同一道题的不同解法
92. [YR7429/english-vocab-cn](https://github.com/YR7429/english-vocab-cn) · ★2 · Python — 【正在构建】《普通高中英语课程标准》词汇表逐条详解：3185 词，含词性、可数性、及物性、不规则变化与熟词生义标注
93. [zerogao/College_examination_information](https://github.com/zerogao/College_examination_information) · ★2 · Python — College entrance examination information by Python
94. [1232RvE/youdao-memorize-vocabulary](https://github.com/1232RvE/youdao-memorize-vocabulary) · ★1 · JavaScript — 基于有道词典笔penos开发的背单词小程序，支持高考英语/四级英语等。
95. [123xzw999/kaoyan-math](https://github.com/123xzw999/kaoyan-math) · ★1 · JavaScript — 考研数学拿高分 · 公式库 + 二级结论 + 题库刷题 + 历年真题 + 手写答题板
96. [1liu7/shuyuan-math](https://github.com/1liu7/shuyuan-math) · ★1 · JavaScript — 高中数学原理学习工具 · 41 条原理五段式推导 / 135 道题库 / 65 道高考真题 / 29 个 Canvas 动画 / 3D 立体几何构造器（三点截面·自动标 A₁B₁C₁）/ 多函数图像绘制器。纯静态零依赖，打开即用。
97. [admin-z-user/word-roam](https://github.com/admin-z-user/word-roam) · ★1 · JavaScript — 浏览式背单词：点击单词显示中文，颜色深浅标记熟悉度。内置高考/四六级/考研/雅思/托福六大词库共 18500 词，支持单词发音、注释、学习统计、自定义词库与数据备份。纯前端零依赖，打开即用。
98. [anlovesy/GaokaoAPP](https://github.com/anlovesy/GaokaoAPP) · ★1 · JavaScript — For students and parents after the college entrance examination results are released, an interpretable college and major…
99. [Baiiugun/gaokao-grammar-cloze](https://github.com/Baiiugun/gaokao-grammar-cloze) · ★1 · JavaScript — 高考英语语法填空分类考点云端做题系统（学生版 + 老师登录版本，87套真题与模拟题/870题）
100. [baimaolv-cloud/gaokao-math-i](https://github.com/baimaolv-cloud/gaokao-math-i) · ★1 · HTML — 新高考Ⅰ卷数学备考工具：考点知识图谱、考点精炼与真题演练（含易错辨析、参数动态演示、可打印题单），支持单文件离线版与PWA文件夹版。纯前端可离线。
101. [BB0813/2026-Guangxi-Vocational-College-Entrance-Exam](https://github.com/BB0813/2026-Guangxi-Vocational-College-Entrance-Exam) · ★1 · C — 2026广西职教高考
102. [BigYellow07/Gaokao-English-Listening](https://github.com/BigYellow07/Gaokao-English-Listening) · ★1 · — — 高考英语听力的练习题
103. [bjnoodles/-](https://github.com/bjnoodles/-) · ★1 · TeX — 北京高考LaTeX版
104. [Carlton-Li/jianguo-vision-of-Chinese-college-entrance-examination](https://github.com/Carlton-Li/jianguo-vision-of-Chinese-college-entrance-examination) · ★1 · — — 川建国版江苏高考
105. [ChenJJ-DZL/wordsteps](https://github.com/ChenJJ-DZL/wordsteps) · ★1 · JavaScript — WordSteps 阶梯背单词 — 离线优先的阶梯式英语词汇学习应用（850基础词 + 中考/高考/四六级/考研/雅思/SAT/托福），内置离线英文释义包。
106. [chenwg3017/gaozhongwuli](https://github.com/chenwg3017/gaozhongwuli) · ★1 · HTML — 北京高中物理学习平台 — 高考知识点全覆盖
107. [cherishman2005/gaokao](https://github.com/cherishman2005/gaokao) · ★1 · — — 湖北高考真题
108. [codewithwu/langgraph-essay-grading](https://github.com/codewithwu/langgraph-essay-grading) · ★1 · HTML — 基于 LangGraph 的高考作文自动评分系统，支持审题立意、论据分析、结构评估、语言文采四维度评分，带评分理由和条件短路机制。
109. [DaWangWh/gaokaoshijuan](https://github.com/DaWangWh/gaokaoshijuan) · ★1 · Typst — a typst pacakge and template of gaokao exam
110. [dc236621911/ExamIns](https://github.com/dc236621911/ExamIns) · ★1 · C++ — 考试指令播放系统——在高考指令基础上添加普通期末考试指令，音频素材，以及指令结构沿用高考指令结构，只是删除部分指令。
111. [denniszmarvi-sketch/changxueEnglish](https://github.com/denniszmarvi-sketch/changxueEnglish) · ★1 · JavaScript — 畅学英语 · 高考英语90天陪跑学习App｜3500词+700短语 词汇筛查、间隔复习，离线可用
112. [digitalsatori/word-atlas-gaokao](https://github.com/digitalsatori/word-atlas-gaokao) · ★1 · HTML — 上海英语高考词汇练习（Word Atlas 改造版）
113. [feifeigongzhu123/chemistry-senior-course](https://github.com/feifeigongzhu123/chemistry-senior-course) · ★1 · HTML — 高中化学动画课 · 45 个知识点 + 88 道高考真题
114. [fihyer/NCEE](https://github.com/fihyer/NCEE) · ★1 · — — 历年高考数学试卷
115. [FIZxingchen/gaokao](https://github.com/FIZxingchen/gaokao) · ★1 · C# — 一款专为生活和考试设计的 Windows 桌面倒计时工具，支持多事件多窗口同时显示、六种动画效果、考试模式与番茄钟，让每一天的冲刺都有仪式感。A Windows desktop countdown tool designed for life and…
116. [foxhuty/gaokao_data_processing](https://github.com/foxhuty/gaokao_data_processing) · ★1 · Python — it is a tool used to analyze exam data for senior high school teachers
117. [frangled123/gaokao-english](https://github.com/frangled123/gaokao-english) · ★1 · Python — 中国高考英语历年试卷｜1950 年起的史料与卷别索引，整卷题组、分角色听力原文、参考答案和解析｜Gaokao English papers and transcripts
118. [halois/bjgaokao20ti](https://github.com/halois/bjgaokao20ti) · ★1 · TeX — 北京高考20题真题汇编
119. [house2008/house-tool-cee](https://github.com/house2008/house-tool-cee) · ★1 · HTML — 子域名跳转页：gktong.house-tool.top → house-tool.top/cee/（高考数学题库）
120. [huonanwholovecomputer/Countdown-to-College-Entrance-Examination](https://github.com/huonanwholovecomputer/Countdown-to-College-Entrance-Examination) · ★1 · Python — 一款基于tkinter的简易桌面高考倒计时工具，提供了14种时间格式。
121. [HUXIYANG202608/HUXIYANG202608-b3u1-word-game-gaokao](https://github.com/HUXIYANG202608/HUXIYANG202608-b3u1-word-game-gaokao) · ★1 · HTML — 外研版必修三 Unit 1 Knowing me, knowing you 高考一轮复习词汇闯关游戏（56词·六模式·含PK对战）
122. [JackPeng-Coder/gaokao-exam-archive](https://github.com/JackPeng-Coder/gaokao-exam-archive) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
123. [jancywang825/gaozhongzuowenpigai](https://github.com/jancywang825/gaozhongzuowenpigai) · ★1 · HTML — 按照北京高考作文批改标准为学生进行作文批改（议论文效果最好）
124. [jielosc/conic-sections-notes](https://github.com/jielosc/conic-sections-notes) · ★1 · TeX — 面向高中生与高考数学复习的圆锥曲线二级结论汇总：椭圆、双曲线、抛物线，附 PDF 讲义与 LaTeX 源码。
125. [JQXJQY/Resource-Collection](https://github.com/JQXJQY/Resource-Collection) · ★1 · — — 江苏职教高考 计算机 学习、复习 考试的相关资料
126. [kkkklooooo/wordle](https://github.com/kkkklooooo/wordle) · ★1 · JavaScript — 高考版wordle,词汇完全由3500词组成,快来背单词
127. [Kuuga-Yusuke/mathweave](https://github.com/Kuuga-Yusuke/mathweave) · ★1 · JavaScript — 数境mathweave是一款给老师和学生使用的数学绘图实验室。函数、解析几何、微积分、三维曲面与高考真题分步演示。MathWeave is a maths graphing lab for teachers and students.
128. [laowangNFS/gaokaoenglishwords](https://github.com/laowangNFS/gaokaoenglishwords) · ★1 · C# — 一个classisland插件，可以在主界面上显示高考英语单词。
129. [laowangNFS/gaokaowordsXML](https://github.com/laowangNFS/gaokaowordsXML) · ★1 · — — 一个高考英语单词的词库，所有人均可免费使用。
130. [LUOLIN926/exam-clock](https://github.com/LUOLIN926/exam-clock) · ★1 · HTML — 网页考试流程与倒计时模拟器，内置 CET-4/CET-6 和高考预设，支持收藏、自定义配置、本地保存及 PWA 离线使用。
131. [lwh9346/2020-](https://github.com/lwh9346/2020-) · ★1 · — — 2020年旧高考生物笔记
132. [lynnled/GK-TL](https://github.com/lynnled/GK-TL) · ★1 · Java — 安卓高考英语听力练习app，收录2011-2026高考英语听力真题共计29套，支持在线下载或导入题库包练习
133. [MakotoRyuu/Makoto-JiSho](https://github.com/MakotoRyuu/Makoto-JiSho) · ★1 · Swift — 小而美的Swift+SwiftUI刷单词app。inspired by Free高考英语。
134. [matrix-air/gewu-learn](https://github.com/matrix-air/gewu-learn) · ★1 · JavaScript — 格物（工作名）· 高中数理化知识地图与真题实验室：人教2019 全16册/29簇/65章/300条逐节要点 + 3道可拖可算高考真题；零依赖零构建静态站，四道机器门全绿
135. [MiroKaku/Self-Taught-Higher-Education-Examinations](https://github.com/MiroKaku/Self-Taught-Higher-Education-Examinations) · ★1 · — — 高等教育自学考试历年真题（各科目）
136. [mukunjin/gaokao-countdown-timer](https://github.com/mukunjin/gaokao-countdown-timer) · ★1 · HTML — A countdown timer for the 2029 Gaokao (college entrance exam).
137. [nalexaiedu/world-math-exams-2026](https://github.com/nalexaiedu/world-math-exams-2026) · ★1 · HTML — Интерактивный атлас выпускных и вступительных экзаменов по математике мира: 115 экзаменов, уровни сложности, темы, сравнение…
138. [NL304/Wordpick_apk](https://github.com/NL304/Wordpick_apk) · ★1 · — — 拾词（WordPick）是一款给高中生的英语工具，只做一件事：把读课文和背单词连起来。拍课文，本机OCR不联网；AI把内容切成独立文章，先预览确认——可改标题、删多余、合并，确认后才花AI费用分析。分析按当前词汇量挑出单词、短语、语法点、作文可用句四类…
139. [NoNameUP/Gaokao-Vocab-Quiz](https://github.com/NoNameUP/Gaokao-Vocab-Quiz) · ★1 · HTML — 高考词汇测试
140. [ouuyu/zhejiang-jishu](https://github.com/ouuyu/zhejiang-jishu) · ★1 · Python — 浙江高考选考 通用技术 联考试题/答案 合集
141. [Panda-li-cyber/Gaokao-Sentences](https://github.com/Panda-li-cyber/Gaokao-Sentences) · ★1 · HTML — 高考真题例句库
142. [Plutoaxz/Spark2300](https://github.com/Plutoaxz/Spark2300) · ★1 · JavaScript — Spark 2300 高考英语核心词汇：15 天 30 组、1320 词，完整释义/搭配/音标，支持点读、搜索、生词本、小测、离线 PWA 与 Android APK。
143. [pxc417/Complex-Geometry-Decomposition-Test-Case-Collection](https://github.com/pxc417/Complex-Geometry-Decomposition-Test-Case-Collection) · ★1 · — — 复数几何分解测试案例集 彭翕成 pxc417@126.om 本文档是论文《几何定理的复数证明与定量扩展》的测试案例集。 为验证所提出算法的有效性，我们应用其解答并扩展了100余道典型几何问题，其中涵盖了中学教材、中高考题目以及国内外数学竞赛中的代表性试题…
144. [sakura0407nj-del/lexigo-gaokao](https://github.com/sakura0407nj-del/lexigo-gaokao) · ★1 · TypeScript — 小学三至六年级与高中英语学习网站：分级词汇、听写、AI练习与批改、错题复习及学习小游戏。手机电脑均可用，无需ChatGPT登录。
145. [Salmonfff/-](https://github.com/Salmonfff/-) · ★1 · JavaScript — 基于艾宾浩斯记忆曲线的高考地理审题训练应用。以江苏高考地理真题为核心，采用百词斩风格的交互式学习卡片，帮助考生高效掌握地理审题技巧。
146. [SHM-white/The-new-college-entrance-examination-scoring-system](https://github.com/SHM-white/The-new-college-entrance-examination-scoring-system) · ★1 · C++ — 新高考赋分模拟
147. [SIANQSQ/College-entrance-examination-countdown-card](https://github.com/SIANQSQ/College-entrance-examination-countdown-card) · ★1 · C++ — College entrance examination countdown card
148. [snowm243/vocabulary-talent](https://github.com/snowm243/vocabulary-talent) · ★1 · HTML — 中考高考英语背单词工具：音标、语音、听写、错词本
149. [softwarelink-net/26-cs-exam-bid](https://github.com/softwarelink-net/26-cs-exam-bid) · ★1 · Vue — 长沙市雅礼洋湖实验中学高考考务系统
150. [sx0528/grades](https://github.com/sx0528/grades) · ★1 · Python — 个人高考成绩追踪系统 · Streamlit 本地应用，支持新高考 3+3 / 3+1+2；学生端成绩追踪与环比分析，教师端班级导入与统计
151. [tanzhiping01/gkchem-exam-map](https://github.com/tanzhiping01/gkchem-exam-map) · ★1 · JavaScript — 高考化学考点分布 · 各省独立命题卷（2022—2026） 一个纯静态的高考化学查询站点：选省份 → 看近五年真题的考试时长、逐题考点与分值、难度分级、模块占比与变化趋势；附带「再选科目赋分速查」和「模考库」两个子应用。
152. [taot38196-bot/gaokao-review-viz](https://github.com/taot38196-bot/gaokao-review-viz) · ★1 · HTML — 高考复习可视化合集 · 2027 高三冲刺作战台（数学/物理/化学交互可视化）
153. [TksCN/hainan-gaokao](https://github.com/TksCN/hainan-gaokao) · ★1 · — — 收录海南省2007年单独/自主命题以来各科高考相关试题 \n Dedicated to National College Entrance Examination(Gaokao) of Hainan Province
154. [Togishou/teaching-materials](https://github.com/Togishou/teaching-materials) · ★1 · HTML — 日语高考教学资料分类浏览站（听力/作文/语法/试卷真题等在线索引）
155. [UncleMarkNew/tkgk](https://github.com/UncleMarkNew/tkgk) · ★1 · Python — 高考试题管理系统，包含学生做题，老师解题，LLM参与解析和诊断规划。
156. [uuair/grammar-site](https://github.com/uuair/grammar-site) · ★1 · Python — 夕夕的高考英语语法复习 · 万法归宗之语法速成（27章 / 2900条电影字幕互译）
157. [walgery/english-grammar](https://github.com/walgery/english-grammar) · ★1 · Python — 中考，高考英语语法学习
158. [walunt/medical-exam-quiz](https://github.com/walunt/medical-exam-quiz) · ★1 · HTML — 成人高考专升本《医学综合》单文件离线刷题系统 · 1317 题（A型921 + B型配伍264 + X型多选132）
159. [xdbzys/gaokao-jpvocab](https://github.com/xdbzys/gaokao-jpvocab) · ★1 · HTML — 背日单 - 高考日语词汇学习App
160. [xdbzys/gaokao-listening-speaking](https://github.com/xdbzys/gaokao-listening-speaking) · ★1 · HTML — 广东高考英语听说练习软件 - 内置高考听说，模拟考试练习
161. [XgSA6/English-Learning-Toolkit](https://github.com/XgSA6/English-Learning-Toolkit) · ★1 · HTML — 英语四级 英语六级 高考英语 | 单词自查工具与短文Web工具 + 配套资料
162. [xhc144-notes/chem-teaching-materials](https://github.com/xhc144-notes/chem-teaching-materials) · ★1 · TeX — 高中化学教学资料：选择性必修1课件、高考一轮知识清单、思维导图、校本课资料
163. [xiaopxuezhang/resource-17](https://github.com/xiaopxuezhang/resource-17) · ★1 · — — Learning resources for: 高考作文素材/人民日报+网文+影视+感动中国人物+...
164. [yxsan2026-maker/GaoKao-English-Words](https://github.com/yxsan2026-maker/GaoKao-English-Words) · ★1 · C# — 高考英语单词背诵应用 (C# .NET MAUI) - 支持安卓手机
165. [Zaxaerith/GaokaoGEO](https://github.com/Zaxaerith/GaokaoGEO) · ★1 · — — 历年高考地理真题整理
166. [zlqin1960/zlqin1960](https://github.com/zlqin1960/zlqin1960) · ★1 · — — 高考语文教研 · 古诗文教学与高考作文
167. [001huang/gaokao-tracker](https://github.com/001huang/gaokao-tracker) · ★0 · HTML — 高考知识点打卡器（离线 PWA）
168. [00539/social-worker-exam-tw](https://github.com/00539/social-worker-exam-tw) · ★0 · Python — 專技高考社會工作師 106-115 年考古題庫與備考工具：4600 題測驗題、230 題申論題、考點索引與法規時效過濾
169. [007fox-bit/dailytalk-web](https://github.com/007fox-bit/dailytalk-web) · ★0 · JavaScript — DailyTalk 英语学习网站：生活场景与高考练习、错题复习、学习卡片和私人统计后台
170. [0Lin00/College-Entrance-Examination-voluntary-recommendation-system](https://github.com/0Lin00/College-Entrance-Examination-voluntary-recommendation-system) · ★0 · Java — A system about gaokao recommend
171. [1001-ux/gaokao-freeyilin](https://github.com/1001-ux/gaokao-freeyilin) · ★0 · — — 刷单词
172. [123GZR/word-dictionary](https://github.com/123GZR/word-dictionary) · ★0 · Kotlin — 为 Galaxy Watch 4 Classic 打造的高考高频词汇词典应用（1269 词，离线可用），支持词库浏览/搜索、单词详情、翻卡背诵、错题集与梗概回顾。Kotlin + Jetpack Compose + Wear OS，MVVM +…
173. [123Q-dotcom/guangdong-spring-exam](https://github.com/123Q-dotcom/guangdong-spring-exam) · ★0 · CSS — 广东省春季高考·依学考 信息平台
174. [1324742810-bot/gaokao-review-backend-v2](https://github.com/1324742810-bot/gaokao-review-backend-v2) · ★0 · — — 高三复习软件后端 - 完全修复版本
175. [1324742810-bot/gaokao-review-fixed](https://github.com/1324742810-bot/gaokao-review-fixed) · ★0 · — — 高三复习软件后端 - 完全修复版本，解决题库、错题统计、学习数据等所有逻辑错误
176. [15399230309/gaokao](https://github.com/15399230309/gaokao) · ★0 · — — 高考复习总结
177. [18300676767/kaodian](https://github.com/18300676767/kaodian) · ★0 · Python — 关于高考试卷的提取和知识点提取，以及实现知识点的管理和维护，后期增加针对学生的考点掌握能力的设计。
178. [18750272826/vocab-app](https://github.com/18750272826/vocab-app) · ★0 · JavaScript — 初中+高考核心词汇背单词应用 PWA
179. [1wri/NationalExamination](https://github.com/1wri/NationalExamination) · ★0 · — — 2026年高考真题卷电子版全套全国卷甲乙一二卷历年语文数学英语物理化学生物政治历史地理文综理综试卷2026新课标近十年五年新高考
180. [34426/Exams](https://github.com/34426/Exams) · ★0 · — — 最新历年高考真题 全国卷地方卷9科含解析 最新高考真题
181. [345379/gk-words](https://github.com/345379/gk-words) · ★0 · HTML — Key English Vocabulary for the College Entrance Examination (Gaokao) – A Ten-Year Perspective (2017–2026)
182. [397436448/vocab-libs](https://github.com/397436448/vocab-libs) · ★0 · — — 多曲线背单词 云端词库（小学/中考/高考/编程）
183. [52ny/gaokao-chinese](https://github.com/52ny/gaokao-chinese) · ★0 · JavaScript — 拾文 · 高三语文真题与知识通关（静态刷题站）
184. [7832782/question-backup](https://github.com/7832782/question-backup) · ★0 · JavaScript — 高考题库备份与导出工具：题库 JSON 导出 + 静态查询页
185. [aa45022/site-planning-study](https://github.com/aa45022/site-planning-study) · ★0 · JavaScript — 本站專為建築師高考「敷地計畫與都市設計」科目打造，系統化整理歷屆申論題與都市設計相關知識。每篇內容包含核心要點、理論基礎、答題框架與實戰策略，幫助考生快速掌握答題邏輯。網站支援依類別（韌性城市、TOD、綠色基盤、都市更新等）、年份、標籤進行篩選…
186. [aabbccddwasd/honglou-lecture-answer-edition](https://github.com/aabbccddwasd/honglou-lecture-answer-edition) · ★0 · — — 《红楼梦》讲义·答案随题版：北京高考真题、京外真题与城区模拟、人物专题；题目与答案逐题对照，附来源与编校说明。
187. [Aaron9691/zhongzhi-exam](https://github.com/Aaron9691/zhongzhi-exam) · ★0 · JavaScript — 中职高考刷题 App (static)
188. [Abbymayun/gaokao-quiz](https://github.com/Abbymayun/gaokao-quiz) · ★0 · JavaScript — 高考基础刷题 - 零基础20天速成
189. [Abyss-of-Dragon/project_english](https://github.com/Abyss-of-Dragon/project_english) · ★0 · JavaScript — 基于《高考英语词汇手册（上海卷）》的网页应用
190. [adigailmichael19-art/english-learning](https://github.com/adigailmichael19-art/english-learning) · ★0 · — — 高中英语 140 分学习方法：118 张方法图的纯文字提炼版，37 页可搜索 PDF，覆盖词汇 / 听力 / 阅读 / 七选五 / 完形 / 应用文 / 续写。
191. [adigailmichael19-art/yuyu-biology-notes](https://github.com/adigailmichael19-art/yuyu-biology-notes) · ★0 · — — 《鱼鱼生物学习方法与知识点汇总》资料库：高考生物学习方法 + 十大模块知识点整理，涵盖实验试剂、细胞代谢、遗传变异、稳态调节、生态、基因工程等，附易错点与答题规范。基于抖音博主「鱼鱼茉鱼」作品整理，仅供学习参考。
192. [AIdevdoer/gaokao-exam-reading-note](https://github.com/AIdevdoer/gaokao-exam-reading-note) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
193. [AIdevdoer/gaokao-exam-source-notes-0824](https://github.com/AIdevdoer/gaokao-exam-source-notes-0824) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
194. [aileen-hhl/gao-ying-yu-pwa](https://github.com/aileen-hhl/gao-ying-yu-pwa) · ★0 · HTML — 高一英语实战台 - 模块化 PWA 网站（译林版词汇 + 高考真题例句 + 真人发音）
195. [aiway2035/zhongkao-gaokao](https://github.com/aiway2035/zhongkao-gaokao) · ★0 · — — 中高考真题练习平台
196. [Alex-APTX-4869/mhlearning](https://github.com/Alex-APTX-4869/mhlearning) · ★0 · HTML — 高中物理知识地图与浙江高考物理真题 · MHLearning 公开网站
197. [alexchen87314-art/gaokao-listening-practice](https://github.com/alexchen87314-art/gaokao-listening-practice) · ★0 · JavaScript — 高考英语听力真题训练系统：成套模拟与短对话、长对话专项练习，支持手机和平板。
198. [amro01/anki-vocab-grader](https://github.com/amro01/anki-vocab-grader) · ★0 · Python — 中小学 / 中高考 Anki 单词精细化分级与“四会”标红工具
199. [Andy-transport/GaokaoQuiz](https://github.com/Andy-transport/GaokaoQuiz) · ★0 · Swift — 高考备考刷题 App（代码公开，题库与原卷图不公开）
200. [archerda123-hue/gaokao-grammar](https://github.com/archerda123-hue/gaokao-grammar) · ★0 · HTML — 高考英语语法思维导图 - 考前扫盲
201. [arshtyi/2026_stellaris_exam](https://github.com/arshtyi/2026_stellaris_exam) · ★0 · Typst — 2026群星高考
202. [arshtyi/2026_ygo_exam](https://github.com/arshtyi/2026_ygo_exam) · ★0 · Typst — 2026游戏王高考卷。
203. [asdfqwe1457/-3500-](https://github.com/asdfqwe1457/-3500-) · ★0 · — — 获课：caoxingit.cn/37457/顾斐高中英语斐然英语突破高考必背词汇3500（完结）
204. [asdfqwe1457/-3500-cs](https://github.com/asdfqwe1457/-3500-cs) · ★0 · — — 获课：caoxingit.cn/37457/顾斐高中英语斐然英语突破高考必背词汇3500（完结）
205. [AugusMice/zhixing](https://github.com/AugusMice/zhixing) · ★0 · TypeScript — 知星 · 把高考复习做成每天愿意打开的东西：题库 + 间隔重复 + 知识星图 + 古诗文栏目 + 答题驱动的星际战斗
206. [baimaolv-cloud/zhejiang-gaokao-chemistry-review](https://github.com/baimaolv-cloud/zhejiang-gaokao-chemistry-review) · ★0 · HTML — 浙江新高考化学·命题人视角离线复习全书（自包含HTML，双击即开）
207. [baimaolv-cloud/zhejiang-gaokao-geography](https://github.com/baimaolv-cloud/zhejiang-gaokao-geography) · ★0 · HTML — 浙江新高考地理选考一本通：真题·考点·解析·易混易错·破解策·知识图谱·命题人视角·互动自测
208. [BaoQizheng/review](https://github.com/BaoQizheng/review) · ★0 · — — 这是本人使用的高考复习资料，来自网络整理AI生成和个人编辑
209. [beaker2009/gaokao-math-textbook](https://github.com/beaker2009/gaokao-math-textbook) · ★0 · Shell — 《猴子也能看懂的高考数学到强基高联》Markdown/LaTeX 教材源码
210. [biyuehu/mathforge](https://github.com/biyuehu/mathforge) · ★0 · C# — 一个基于本地题库的高考数学刷题桌面应用，用 WPF (.NET) 构建，内置 LaTeX 公式渲染。
211. [brifed/qingjian-history-quiz](https://github.com/brifed/qingjian-history-quiz) · ★0 · JavaScript — 青简 · 高中历史刷题：841 道带出处的高考真题与模拟题（静态网页）
212. [Calvin1-tech/yuwen-tiku](https://github.com/Calvin1-tech/yuwen-tiku) · ★0 · HTML — 高考语文真题刷题册：272 题全国卷真题 + 期末专项，带答案解析、SM-2 间隔复习、错题本、限时模考（单文件 / PWA）
213. [Can0702/gaokao-essay-site](https://github.com/Can0702/gaokao-essay-site) · ★0 · HTML — 2020-2026 全国一卷高考作文学习网页
214. [cgy678/TG](https://github.com/cgy678/TG) · ★0 · HTML — 中职机械类技能高考题库1
215. [changzehuanbb-collab/ebb-vocab-app](https://github.com/changzehuanbb-collab/ebb-vocab-app) · ★0 · — — 基于艾宾浩斯遗忘曲线的高考核心词汇学习工具
216. [chencady/word-game](https://github.com/chencady/word-game) · ★0 · JavaScript — 高考高频651个单词背单词软件
217. [cheng-bai/gaokao-subject-two-textbooks](https://github.com/cheng-bai/gaokao-subject-two-textbooks) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
218. [chenghaosong407-sketch/College-Entrance-Exam-English-Essay-Grading-System](https://github.com/chenghaosong407-sketch/College-Entrance-Exam-English-Essay-Grading-System) · ★0 · — — 通过最权威最专业的教师经验，给学生进行江苏省新高考英语一卷英语应用文写作和读后续写的批改句式升级指导范文拆解
219. [chengjinxt/CEEPP](https://github.com/chengjinxt/CEEPP) · ★0 · TypeScript — 高考真题 College Entrance Examination Past Papers
220. [chenwg3017/gaozhongshuxue](https://github.com/chenwg3017/gaozhongshuxue) · ★0 · HTML — 北京高中数学学习平台 — 高考知识点全覆盖
221. [ChenXin-2009/chinese-english-word-replacer](https://github.com/ChenXin-2009/chinese-english-word-replacer) · ★0 · Python — Tampermonkey 用户脚本用英语高考词汇替换中文定义，并带有悬停工具提示。A Tampermonkey userscript that replaces Chinese definitions with English Gaokao…
222. [chenyuchen2008-pixel/geography-notes](https://github.com/chenyuchen2008-pixel/geography-notes) · ★0 · HTML — 地理手记 🌏 一个文科生的浙江高考地理选考笔记。转动天球，追踪洋流，读懂板块与锋面，从一张「地落」照片推导月球的位置。
223. [chenyuqing/gaokao-review](https://github.com/chenyuqing/gaokao-review) · ★0 · JavaScript — 🍉 西瓜高考｜数学、化学、物理、英语、单词。离线学习、知识树、交互实验、间隔复习与随身助教；Android 普通版 / Codex CLI 双版本。
224. [chinese-exam/gaokao](https://github.com/chinese-exam/gaokao) · ★0 · — — 高考
225. [chrisocling/wordpack-gaokao](https://github.com/chrisocling/wordpack-gaokao) · ★0 · HTML — Wordpack · 拆词记（高考版）：高考英语词卡、拼写练习与一分钟开包
226. [chronoYuriX/ExamCountdown](https://github.com/chronoYuriX/ExamCountdown) · ★0 · C++ — 最简单的高考倒计时程序！
227. [chy100117-pixel/GoalHigh](https://github.com/chy100117-pixel/GoalHigh) · ★0 · JavaScript — GoalHigh 是一款专为高效背单词而设计的 Web 应用程序。它集成了 3781 个精选英语单词，主要覆盖高考及高频学术词汇，并深度集成了科学的复习系统和番茄钟工具。
228. [ckzhang19-netizen/henan-exam-news](https://github.com/ckzhang19-netizen/henan-exam-news) · ★0 · Python — 河南高考信息
229. [cnliuyuan/-](https://github.com/cnliuyuan/-) · ★0 · — — 全网最全的高考试题库
230. [CodeNomad42-0/gaokao-analyzer](https://github.com/CodeNomad42-0/gaokao-analyzer) · ★0 · Vue — 江苏高考真题逐题知识点分析 · Vue 3 + Vite，桌面/手机自适应
231. [Cognifair/bio-exam-index](https://github.com/Cognifair/bio-exam-index) · ★0 · — — 高考生物 5 年真题卡引用索引（1097 题 / 218 考点）
232. [Cognifair/chem-exam-index](https://github.com/Cognifair/chem-exam-index) · ★0 · — — 高考化学 5 年真题卡引用索引（1171 题 / 93 考点）
233. [coocoochul/funwords](https://github.com/coocoochul/funwords) · ★0 · — — FunWords-高考趣味背单词
234. [cosinXx/gaozhong-wenke-xuanzetiku](https://github.com/cosinXx/gaozhong-wenke-xuanzetiku) · ★0 · TypeScript — 高中文科选择题库系列 · 高考政治选择题库（离线刷题 App，React + Capacitor，1302 题）。作者：cosinX
235. [danning77777/gaokao-vocab](https://github.com/danning77777/gaokao-vocab) · ★0 · JavaScript — 高考英语3500词汇记忆网站
236. [datasciencebyexample/gaokao](https://github.com/datasciencebyexample/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
237. [Dharmachi/gaokao-vocab-app](https://github.com/Dharmachi/gaokao-vocab-app) · ★0 · JavaScript — 高考高频词汇 688 · 每日任务背词 PWA
238. [diyanqi/shuati-old](https://github.com/diyanqi/shuati-old) · ★0 · TypeScript — 浙江高考各地模拟题库
239. [dmsswa/gaokao-english-reading-vocabulary](https://github.com/dmsswa/gaokao-english-reading-vocabulary) · ★0 · HTML — 高考英语阅读词汇筛选工具 v0.5 · Vocabulary distribution, levels and topics across 118 reading passages. Includes an offline explorer and…
240. [doctor-who-134/-](https://github.com/doctor-who-134/-) · ★0 · — — 服务于高考的刷题学习，还有论坛的软件
241. [DodgeHo/physics-pdf-to-latex](https://github.com/DodgeHo/physics-pdf-to-latex) · ★0 · Python — > 为 tapphysics 服务：把高中物理试卷 / 高考真题 PDF 转为 MathLive 规范的 LaTeX 源码，按题裁切电路图与装置图为本地图片，并为每题配自写解析。
242. [Ds767/2022-college-entrance-examination](https://github.com/Ds767/2022-college-entrance-examination) · ★0 · — — 2022高考
243. [dsfgfdg12345/-3500-](https://github.com/dsfgfdg12345/-3500-) · ★0 · — — 获课：caoxingit.cn/37457/顾斐高中英语斐然英语突破高考必背词汇3500（完结）
244. [dsfgfdg12345/-3500-dad](https://github.com/dsfgfdg12345/-3500-dad) · ★0 · — — 获课：caoxingit.cn/37457/顾斐高中英语斐然英语突破高考必背词汇3500（完结）
245. [dundun678/yun](https://github.com/dundun678/yun) · ★0 · HTML — gaokao exam rebort
246. [dyytian/gaokao-bio-trace](https://github.com/dyytian/gaokao-bio-trace) · ★0 · Python — 新高考生物试题与顶刊论文溯源：2020–2026 新高考生物卷逐题对照表（2025–2026 系统溯源 + 2020–2024 定向回溯）。仅含事实性书目信息与对照判断，不含试题原文、答案解析及论文全文。
247. [EdisonFan/gaokao-words-flashcards](https://github.com/EdisonFan/gaokao-words-flashcards) · ★0 · HTML — 高考3500词查询与闪卡学习网页（人教版七本教材出现标记，初始隐藏释义）
248. [EdwinGhreiC/gaokaotiku](https://github.com/EdwinGhreiC/gaokaotiku) · ★0 · ASP — 高三理论复习题库
249. [Emrysryu/gaokao-wenyan](https://github.com/Emrysryu/gaokao-wenyan) · ★0 · JavaScript — 高考文言文基础练习小题
250. [erx888666/hubei-history-map](https://github.com/erx888666/hubei-history-map) · ★0 · HTML — 湖北高考历史知识地图 · 高三历史复习网页
251. [f82528312f/architect-exam-lab](https://github.com/f82528312f/architect-exam-lab) · ★0 · HTML — 2021–2025 建築師高考逐題模擬考網站，支援計時、計分與錯題重做。
252. [fchange/gaokao-vocab-checker](https://github.com/fchange/gaokao-vocab-checker) · ★0 · JavaScript — 键盘优先的高考英语词汇自检工具，内置 3876 个词汇，支持本地保存与导出。
253. [FDQWERT/xiaomi-band-words](https://github.com/FDQWERT/xiaomi-band-words) · ★0 · HTML — 小米手环 8 Pro 背单词快应用（Xiaomi Vela）：高考 3500 词、每日新词量可选、SM-2 复习调度
254. [feifeigongzhu123/physics-senior-course](https://github.com/feifeigongzhu123/physics-senior-course) · ★0 · HTML — 高中物理动画课：124 个知识点，3 步动画 + 语音 + 练习 + 50 道高考真题。
255. [feifeigongzhu123/vocab-notes-3f7b1c](https://github.com/feifeigongzhu123/vocab-notes-3f7b1c) · ★0 · JavaScript — 高考英语词汇静态站（随机地址，不公开列出）
256. [feng111test/quiz-web](https://github.com/feng111test/quiz-web) · ★0 · JavaScript — 高考化学网站在线刷题
257. [FENGYYFF/gaokao_exam_result_check](https://github.com/FENGYYFF/gaokao_exam_result_check) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
258. [FiveFingersMountain/for-xuan-liaoning-2026](https://github.com/FiveFingersMountain/for-xuan-liaoning-2026) · ★0 · JavaScript — For宣 · 高中数学错题研究、辽宁适用高考真题与间隔复习
259. [FlingSu/BetweenTheDreams](https://github.com/FlingSu/BetweenTheDreams) · ★0 · C++ — 本作品使用Cocos2d-x引擎设计并开发了一款单机版叙事解谜游戏，名为《梦境之间》。玩家扮演主角“捕梦者”，先后经历三个光怪陆离的梦境：身处河流中心寻找正确的上岸方向、在怪物穷追不舍之下逃离至出口、参加高考并解答奇奇怪怪的试题…
260. [floraqhj/wordgame](https://github.com/floraqhj/wordgame) · ★0 · HTML — 高考英语考纲单词消消乐a
261. [frankieleung-cdudjf/gaokao-review](https://github.com/frankieleung-cdudjf/gaokao-review) · ★0 · Dart — 高中理科核心提分复习系统 - Flutter
262. [FungluiKoo/Python-for-College-Entrance-Exam](https://github.com/FungluiKoo/Python-for-College-Entrance-Exam) · ★0 · Python — For Gaokao examinees in Zhejiang Province of China. Also suitable for new learners with no prior programming experience.
263. [Fuyu2009/exam-vocab-analyzer](https://github.com/Fuyu2009/exam-vocab-analyzer) · ★0 · — — Exam Vocab Analyzer 面向英语考试的词汇分析skills，支持高考/四六级/考研/雅思真题与文本分析。基于Python，本地运行、轻量高效，助力精准备考。（用于openclaw）
264. [gaicuoben/CNExams](https://github.com/gaicuoben/CNExams) · ★0 · HTML — 中考真题 高考真题 可在线查看
265. [gakaoo/gakaoo.github.io](https://github.com/gakaoo/gakaoo.github.io) · ★0 · CSS — GaKaOO 高考全科复习站
266. [garywang1982-tech/Gaokao-Vocabulary](https://github.com/garywang1982-tech/Gaokao-Vocabulary) · ★0 · HTML — 高考核心词汇复习
267. [georgelongyun/funwords-game](https://github.com/georgelongyun/funwords-game) · ★0 · TypeScript — FunWords - 高考趣味背单词游戏 | Pixel-style vocabulary learning game
268. [giabom163/gaokzx](https://github.com/giabom163/gaokzx) · ★0 · Python — 高考真题 PDF 八阶段流水线：采集 / 去水印 / 重命名 / OCR 文字层 / 质控 / 清广告 / 打包 / 验收
269. [githubbzxs/gaokao-public-assets](https://github.com/githubbzxs/gaokao-public-assets) · ★0 · HTML — 高考资料公开下载文件
270. [Githubtiger123/NEMT_C](https://github.com/Githubtiger123/NEMT_C) · ★0 · — — 职教高考C语言练习
271. [gongyang-guohua/beijing_gaokao](https://github.com/gongyang-guohua/beijing_gaokao) · ★0 · HTML — May this little tool be the ultimate sanity-saver for stressed-out students and their even-more-stressed-out parents. Here's to…
272. [gothening/zhejiang2026-english-gaokao-model-test-exampaper-by-question-type](https://github.com/gothening/zhejiang2026-english-gaokao-model-test-exampaper-by-question-type) · ★0 · — — 浙江26年模拟题分题型整理
273. [GradShu/GradShu-The-national-college-entrance-examination](https://github.com/GradShu/GradShu-The-national-college-entrance-examination) · ★0 · — — The national college entrance examination
274. [gxwtf/gxexercise](https://github.com/gxwtf/gxexercise) · ★0 · TypeScript — Guangxue Exercise: Online Problem Set Customized for National College Entrance Exam(高考) in China
275. [haishiqiguai/quick-vocab-pwa](https://github.com/haishiqiguai/quick-vocab-pwa) · ★0 · TypeScript — 完美适配「陶大背单词法」的本地优先背单词 PWA，支持高考词库、导入、复习与备份
276. [Halienzo/ningyuyu-word-adventure](https://github.com/Halienzo/ningyuyu-word-adventure) · ★0 · HTML — 宁鱼鱼的高考单词冒险 - 高考英语词汇训练系统
277. [hangmozhilu/hangmozhilu.github.io](https://github.com/hangmozhilu/hangmozhilu.github.io) · ★0 · — — 成考刷题：政治时政100题 + 高数一历年真题
278. [hjki156/MDView](https://github.com/hjki156/MDView) · ★0 · TeX — 该 repo 由旋光异构的 零音LyRin-owo 和 雾色深海_sc 创建，用于存储「赴尘杯」2025 年高考模拟测试卷 的相关工程文件。
279. [Hlshyyy/shijian-history](https://github.com/Hlshyyy/shijian-history) · ★0 · — — 史鉴·历史大事件年代检索：600 条历史事件、高考真题、可缩放双轨年代轴
280. [huhehen/gaokao-2026-listening](https://github.com/huhehen/gaokao-2026-listening) · ★0 · HTML — 2026 高考英语全国 I 卷听力练习页（河南适用）· 题目+裁剪音频+原文逐句高亮
281. [huohuo166/voclapp](https://github.com/huohuo166/voclapp) · ★0 · HTML — 高考单词学习应用
282. [hustwenchao/gaokao](https://github.com/hustwenchao/gaokao) · ★0 · — — 收录历年高考试题，用于测试各类LLMs的能力
283. [hvrrgfe/beisong](https://github.com/hvrrgfe/beisong) · ★0 · — — 背诵助手 - 高考语文古诗文 + 英语词汇背诵工具
284. [hvrrgfe/beisong-helper](https://github.com/hvrrgfe/beisong-helper) · ★0 · HTML — 背诵助手 - 高考语文古诗文+英语词汇+不规则动词背诵工具
285. [HYCC295/examcalendar](https://github.com/HYCC295/examcalendar) · ★0 · — — 高考倒计时
286. [iamhahawen/Grammar-Reading-Practicing-System-for-Entrance-Examination-Gao_Kao-](https://github.com/iamhahawen/Grammar-Reading-Practicing-System-for-Entrance-Examination-Gao_Kao-) · ★0 · — — 本平台依托历年高考英语语法填空官方真题搭建，聚焦词形变换核心考点专项训练。平台完整收录新高考、全国甲乙卷及各地自主命题真题，覆盖名词、动词、形容词、副词、连词、代词等全部词类变形考法，囊括时态语态、非谓语、比较等级、名词单复数、词性转换等高频题型…
287. [IDiDidiDiDidi/IDiDidiDiDidi-College-entrance-examination-application](https://github.com/IDiDidiDiDidi/IDiDidiDiDidi-College-entrance-examination-application) · ★0 · PLpgSQL — 往年山东高考成绩查询系统
288. [igweek/english-main](https://github.com/igweek/english-main) · ★0 · JavaScript — 面向高考英语词汇的本地优先背词 App
289. [ilyskyo/china-college-entrance-chinese](https://github.com/ilyskyo/china-college-entrance-chinese) · ★0 · HTML — 中国高考语文备考读本：高中古诗文原文、逐篇注释、作文思辨句法。Handbooks for the Chinese subject of China's National College Entrance Examination.
290. [itpromiseland/WordFocus](https://github.com/itpromiseland/WordFocus) · ★0 · HTML — 护眼背单词：跟着小球做眼球追视、视线在远近之间反复调焦，远处的单词浮现时选出中文释义。高考/考研/雅思/GRE 四套词库，网页打开即用。
291. [jasonjiang29/ILoveEnglish](https://github.com/jasonjiang29/ILoveEnglish) · ★0 · TypeScript — 上海高考词汇 PWA
292. [jaygitboy/Hubei-College-Entrance-Examination-Volunteer-Application-System.](https://github.com/jaygitboy/Hubei-College-Entrance-Examination-Volunteer-Application-System.) · ★0 · C++ — Hubei College Entrance Examination Volunteer Application System --HUST IC C Language Course Design
293. [JessicaWen1/-funwords](https://github.com/JessicaWen1/-funwords) · ★0 · — — 高考趣味背单词游戏 - 像素风格词汇学习应用
294. [Jillax/gaokao-history-papers](https://github.com/Jillax/gaokao-history-papers) · ★0 · HTML — 2015-2026 新高考历史历年真题开放资料库（含六维评分与静态检索站）
295. [jinxiuqilin/mubiaolian](https://github.com/jinxiuqilin/mubiaolian) · ★0 · HTML — 目标链 mubiaolian.com —— 初高中知识目标站，链式知识图谱 + 高考真题门户，纯静态实现
296. [Jrzq-MEMZ/chee_exam_wallpaper](https://github.com/Jrzq-MEMZ/chee_exam_wallpaper) · ★0 · HTML — 一款针对高考开发的Wallpaper Engine壁纸。利用Node.js实现了web版设置，可修改考试类型，壁纸选择，主题选择等。
297. [judd-chen/tiku-system](https://github.com/judd-chen/tiku-system) · ★0 · — — 中高考知识点题库、错因标签库
298. [July-ocean/writing-material-hub](https://github.com/July-ocean/writing-material-hub) · ★0 · JavaScript — 高考作文素材收集交流平台（Node 零依赖后端 + Supabase 持久存储）
299. [jun864-runner/gaokao-reading-logic](https://github.com/jun864-runner/gaokao-reading-logic) · ★0 · JavaScript — 高考英语阅读理解底层逻辑 · 拆书笔记：22 篇真题 + 86 道答案 + 方法/结构/陷阱，附在线拆书网页
300. [KANONKEYAIR/Countdown-to-college-entrance-examination](https://github.com/KANONKEYAIR/Countdown-to-college-entrance-examination) · ★0 · C++ — 高考倒计时小工具2023年
301. [kaylee630-afk/3500Vocab](https://github.com/kaylee630-afk/3500Vocab) · ★0 · Swift — 基于 SwiftUI 的高考 3500 词记忆 App，支持随机 30 词、按字母背单词、无尽模式和错题本分级。
302. [KenRouKoro/Countdown-of-College-Entrance-Examination](https://github.com/KenRouKoro/Countdown-of-College-Entrance-Examination) · ★0 · Java — 《Countdown of College Entrance Examination》 高考倒计时程序
303. [KevinFu99/hihoCoder](https://github.com/KevinFu99/hihoCoder) · ★0 · — — 高考爆炸了 做会hiho题 就当复习竞赛了
304. [kuangketongxue/gaokao-shortcuts](https://github.com/kuangketongxue/gaokao-shortcuts) · ★0 · JavaScript — 高考选填题抢分技巧速查 · 通用方法/特殊技巧/二级结论，每条自带验证状态，全科全适 | Gaokao exam shortcuts, each entry carries a verification status
305. [KuzuryuYaichi-0721/gaokao-beijing-2016-2026](https://github.com/KuzuryuYaichi-0721/gaokao-beijing-2016-2026) · ★0 · — — Beijing Gaokao questions 2016-2026 (purchased compilation; CC BY 4.0), with underline/dot markers.
306. [lampze/skillexamword](https://github.com/lampze/skillexamword) · ★0 · Shell — 武汉市技能高考的全部英语单词
307. [lei11118/worker](https://github.com/lei11118/worker) · ★0 · Python — 高考错题权重分析：录入错题 → 按难度 × 频次 × 分值计算知识点权重 → 输出复习优先级排行（Flask + SQLite）。
308. [leovchen/gdgkls](https://github.com/leovchen/gdgkls) · ★0 · HTML — 广东新高考 · 历史题库系统
309. [LightYourJourney/gaokao-physics-latex](https://github.com/LightYourJourney/gaokao-physics-latex) · ★0 · TeX — 高考物理真题（湖南卷为主）LaTeX 题库与含解析 Markdown
310. [Ligret2007/LanGouBei](https://github.com/Ligret2007/LanGouBei) · ★0 · Dart — 在读高三生vibecoding的纯开源，无广告离线英语背单词APP。内置高考、四六级、雅思等词库，支持自定义词库导入，用户数据导入导出。
311. [likaku/gaokaomath-analysis](https://github.com/likaku/gaokaomath-analysis) · ★0 · — — 高考数学真题量化回测引擎 — Quantitative backtesting for Gaokao math prediction
312. [likaku/gaokaomath-quant](https://github.com/likaku/gaokaomath-quant) · ★0 · — — 高考数学真题量化回测引擎 — Quantitative backtesting framework for Gaokao math exam prediction
313. [liuslevis/gaokao-exam-full](https://github.com/liuslevis/gaokao-exam-full) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
314. [LIUYIWEN-123/shijie-math](https://github.com/LIUYIWEN-123/shijie-math) · ★0 · HTML — 拾阶数学 · 高考数学知识点与历年全国卷练习
315. [LJ-SX/001-LJ-Focus-Study](https://github.com/LJ-SX/001-LJ-Focus-Study) · ★0 · JavaScript — 专注学堂 · 高考/中考英语记忆曲线与精选资料在线体验版（脱敏静态版）
316. [ljm399/08b-ExamMonitor-vue3](https://github.com/ljm399/08b-ExamMonitor-vue3) · ★0 · Vue — 这是一个**基于 Vue3 的考场智控系统可视化平台**，实现了考场实时监控、考生状态管理、设备监控、环境监测、异常统计等核心功能。系统采用现代化的前端技术栈，通过数据可视化技术将考场数据以直观、美观的方式呈现，帮助管理人员实时掌握考场状态，提高考试管理效率。
317. [lovedemon-der/gaokao-listening-app](https://github.com/lovedemon-der/gaokao-listening-app) · ★0 · JavaScript — 高考英语听力在线刷题与精听工作台（支持本地音频上传、倍速、考场声学模拟、在线批改与原文对照）
318. [luckyaladdin/guishu-tiku](https://github.com/luckyaladdin/guishu-tiku) · ★0 · JavaScript — 桂数题库：广西高考数学真题与模拟卷
319. [lXQ-2008/gaokao-mock-exams](https://github.com/lXQ-2008/gaokao-mock-exams) · ★0 · HTML — 高考模拟题精选
320. [lynx-Cs/blog](https://github.com/lynx-Cs/blog) · ★0 · HTML — 一个编程初学小白的个人博客源码｜2024 年开始学 Python 和 C 语言，用 Vibe Coding 一边做一边学，记录学习笔记、折腾过程与职教高考资料库。
321. [Lyx721188/gaokao-vocab-obsidian](https://github.com/Lyx721188/gaokao-vocab-obsidian) · ★0 · — — 高考英语大纲词汇 Obsidian 笔记版：3806 词，每词一篇笔记，含音标、词性、释义与掌握进度属性 | Gaokao English vocabulary as Obsidian markdown notes (MIT)
322. [mahe7980-dev/gaokao3900](https://github.com/mahe7980-dev/gaokao3900) · ★0 · TypeScript — 单词
323. [mammut001/gaokaotutor-demo](https://github.com/mammut001/gaokaotutor-demo) · ★0 · TypeScript — GaokaoTutor evaluation summary and an offline Python demo using synthetic examples
324. [maybe12479/word-flash-APP](https://github.com/maybe12479/word-flash-APP) · ★0 · — — 升学与考试单词快速闪记训练工具，覆盖小学、中考、高考、四六级、专四专八、雅思、托福共 53,800 词，支持 Web / PWA / Android / iOS 全平台，离线可用。
325. [mayyyku-design/landscape-mock-exam](https://github.com/mayyyku-design/landscape-mock-exam) · ★0 · — — 景觀高考與地方特考考古題及計時模擬練習網站
326. [miaojulin2-byte/bubei-gaokao](https://github.com/miaojulin2-byte/bubei-gaokao) · ★0 · Kotlin — 不背高考：整合古文、古诗文背诵与生物的离线 Android 应用，复用不背古文 UI 与 FSRS-6。
327. [microkbcrt/GaokaoZhanCiJiang](https://github.com/microkbcrt/GaokaoZhanCiJiang) · ★0 · HTML — 高考3500考纲单词记忆软件
328. [mikefu24/gaokao-english-app](https://github.com/mikefu24/gaokao-english-app) · ★0 · TypeScript — 高考英语真题刷题 App — 阅读、七选五、完形填空
329. [Mimitea/60-App](https://github.com/Mimitea/60-App) · ★0 · JavaScript — 60篇外刊阅读 · 高考必备核心词 — 21篇外刊568个高考核心词翻转单词卡 PWA（iOS 可添加到主屏）
330. [Mindyzhoucc/funwords](https://github.com/Mindyzhoucc/funwords) · ★0 · — — FunWords 高考趣味背单词游戏 - 像素风格PWA应用
331. [mjf81/gaokao-math-idea-dictionary](https://github.com/mjf81/gaokao-math-idea-dictionary) · ★0 · — — 按题干信号词路由的高考数学思路字典：不按知识点组织，专治"拿到题没思路"。28 条目 + 十年 215 题考频挂载，4 批盲测 295 题位、误导率 0。附完整索引编制方法论，欢迎数学老师/教研者到 Discussions 拍砖。
332. [Mossbird-01/zhongkao](https://github.com/Mossbird-01/zhongkao) · ★0 · HTML — 致敬我的青春。这是我在初中阶段花了很长时间写的，查了不少资料，看了不少教程，写的一份倒计时，其实原理很简单，但我却写了好久好久，改了一次又一次，这固然很可笑，但终而我也完成了。如今中考早已结束，下一次写就是高考了。
333. [MuqueX/gaokao-geography](https://github.com/MuqueX/gaokao-geography) · ★0 · HTML — 中国高考地理历年真题、答案解析与评分细则整理 · 可溯源、不编造
334. [MW-dotcom-prog/word-app](https://github.com/MW-dotcom-prog/word-app) · ★0 · TypeScript — 一个利用艾宾浩斯遗忘曲线建成的包含高考，四六级，雅思，托福必备单词的背词软件
335. [nanami988/-](https://github.com/nanami988/-) · ★0 · — — 高考资料
336. [newlife20181115-cmyk/taiwan-accounting-exam](https://github.com/newlife20181115-cmyk/taiwan-accounting-exam) · ★0 · HTML — 高考三級會計考古題練習與講義
337. [nextuser/cdict](https://github.com/nextuser/cdict) · ★0 · — — 一个命令行字典工具，通过命令行查询英文单词的中文含义，显示英文读音，中文含义，词语频率，是否高考 考研 CET-4单词
338. [NFHorizon/fujian-gaokao-handbook](https://github.com/NFHorizon/fujian-gaokao-handbook) · ★0 · HTML — 福建高考数学/物理/化学/生物考点与知识点手册（2021–2026 真题）
339. [nizitao/word3500-public](https://github.com/nizitao/word3500-public) · ★0 · Python — 零依赖的高考英语 3500 词汇学习平台 · Python 标准库 + SQLite + 原生前端
340. [pellx/gaokao-exam](https://github.com/pellx/gaokao-exam) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
341. [pennywu0525/national-exam-english-rpg](https://github.com/pennywu0525/national-exam-english-rpg) · ★0 · JavaScript — 國考英文單字冒險｜高考三級英文練習 RPG
342. [piaozhimin/Guidance_gaokao](https://github.com/piaozhimin/Guidance_gaokao) · ★0 · TSQL — College entrance examination voluntary filling guidance website.
343. [PL-FE/uni-app-cee](https://github.com/PL-FE/uni-app-cee) · ★0 · SCSS — uni-app 高考 college entrance examination
344. [public1980/gaokao](https://github.com/public1980/gaokao) · ★0 · — — 真题
345. [qaq3533az/fenmiao-exam-timer](https://github.com/qaq3533az/fenmiao-exam-timer) · ★0 · Java — 分秒 · 面向山东高考考生的离线限时训练计时器，支持 Windows 和 Android、动态时间均摊与训练复盘。
346. [qcy-1023/chuankao-math](https://github.com/qcy-1023/chuankao-math) · ★0 · JavaScript — 川考数学工坊：人教A版，四川新高考Ⅱ卷真题、变形专题、坐标系、圆锥曲线和立体几何
347. [r1uda/dixuewang](https://github.com/r1uda/dixuewang) · ★0 · JavaScript — 地学网 · 高考作文批改、图片识别和金句润色
348. [rejuvenatist/aihub-exams](https://github.com/rejuvenatist/aihub-exams) · ★0 · — — 集中了备考中国高考、考研、自考本科的所有AI技术和方法
349. [renweihan/40-3500](https://github.com/renweihan/40-3500) · ★0 · — — 40篇短文搞定高考3500个单词英语兔版
350. [RosslynKira/math-functions](https://github.com/RosslynKira/math-functions) · ★0 · HTML — 高考函数图像复习网站
351. [runan520/HNGK_BigData](https://github.com/runan520/HNGK_BigData) · ★0 · — — 河南省高考英语单词词频（大数据技术）
352. [saltfish233/Countdown-to-college-entrance-examination](https://github.com/saltfish233/Countdown-to-college-entrance-examination) · ★0 · C++ — Countdown to college entrance examination by C++
353. [Samm-Fang/simple-typegame](https://github.com/Samm-Fang/simple-typegame) · ★0 · JavaScript — 对GPT5能力的测试项目，能够让用户在练习打字的同时记忆英语单词（随附高考高频单词）
354. [seaflasher/gaokao-vocab](https://github.com/seaflasher/gaokao-vocab) · ★0 · HTML — 高考英语高频词 离线背单词 (PWA)
355. [senxichong/easierExamPrepare](https://github.com/senxichong/easierExamPrepare) · ★0 · — — my experience of chinses gaokao
356. [shangeiai/essaycorrection-gstack](https://github.com/shangeiai/essaycorrection-gstack) · ★0 · — — 高考续写作文批改-gstack版本
357. [shangeiai/essaycorrection-hybrid](https://github.com/shangeiai/essaycorrection-hybrid) · ★0 · — — 高考续写作文批改-gstack 与 superpowers 混合版
358. [shangeiai/essaycorrection-superpowers](https://github.com/shangeiai/essaycorrection-superpowers) · ★0 · — — 高考续写作文批改-superpowers版本
359. [SheldonCircleCooper/2027ChinaGaokao53math](https://github.com/SheldonCircleCooper/2027ChinaGaokao53math) · ★0 · — — 2027版的53数学资料，适用于高考生。
360. [Shenyang-Fang/-](https://github.com/Shenyang-Fang/-) · ★0 · HTML — 随着信息技术的飞速发展，计算机题库系统在教育、培训和技能高考等领域得到了广泛应用。题库系统不仅能够高效地存储和管理大量试题，还能根据用户需求实现在线测试和成绩分析等功能。然而，当前题库系统的设计与开发仍面临诸多挑战，如题库的动态更新、个性化推荐…
361. [ShiningGum999/exam-invigilator-draw](https://github.com/ShiningGum999/exam-invigilator-draw) · ★0 · — — the system is used for China's 3+1+2 Gaokao examination affairs.
362. [shuang-meng/gaokao-vocabulary](https://github.com/shuang-meng/gaokao-vocabulary) · ★0 · Python — Gaokao English vocabulary ranked by frequency in real exam papers (2008-2026)
363. [Simiely/gaokao-research](https://github.com/Simiely/gaokao-research) · ★0 · HTML — 高考与大学考试新风向调研：政策原文 + 真题实证 + 结论校准
364. [SiriusSagittariusPROMAX/gaokao-bio-assets](https://github.com/SiriusSagittariusPROMAX/gaokao-bio-assets) · ★0 · — — 高中生物教材插图临时图床（幕布导入用，可删）
365. [Sk-22-2-11/Gaokao-Analyze-Application](https://github.com/Sk-22-2-11/Gaokao-Analyze-Application) · ★0 · Python — National College Entrance Examination Application
366. [sky1249/person-words](https://github.com/sky1249/person-words) · ★0 · HTML — need 的高考单词本 - 北师大1998词 艾宾浩斯复习 打卡督促 离线背单词应用
367. [SmoggyTing/Elementary-function-](https://github.com/SmoggyTing/Elementary-function-) · ★0 · TeX — 新高考对学生的要求日渐提高，数学学科难度不断增大. 大家反应的结果是教材课本的广 度深度和考试难度严重不匹配，也就是掌握了课本的知识但也无法很好应付考试. 为此，本书从新的 角度出发，结合笔者个人学习经验和理解，采用大体方向相同…
368. [snomiao/gaokao_timer_wallpaper](https://github.com/snomiao/gaokao_timer_wallpaper) · ★0 · — — 高考倒计时桌面壁纸 / Gaokao Countdown Wallpaper - Auto-refreshing desktop wallpaper showing countdown to college entrance exam
369. [sr-lxd/sofia-vocabulary](https://github.com/sr-lxd/sofia-vocabulary) · ★0 · Python — English vocabulary trainer (Flask + SQLite) with SM-2 spaced repetition and built-in word lists. 背单词工具：SM-2 间隔重复，内置小学、初中、高考词库。
370. [StellaJiang-2026/CCEE](https://github.com/StellaJiang-2026/CCEE) · ★0 · — — 中国高考笔记与资料整理
371. [suakxbifksl/guangxi-gaokao-review](https://github.com/suakxbifksl/guangxi-gaokao-review) · ★0 · HTML — 广西高考复习系统
372. [suhexia/ExaminationCountDown](https://github.com/suhexia/ExaminationCountDown) · ★0 · HTML — 一个高考倒计时网页
373. [SuiYueMengHen/GaokaoTeX](https://github.com/SuiYueMengHen/GaokaoTeX) · ★0 · TeX — XeLaTeX templates for Chinese exams, featuring A3/A4 papers, A/B answer sheets, two-column layouts, sealing lines and…
374. [sujingbin1999/earth-code-geo](https://github.com/sujingbin1999/earth-code-geo) · ★0 · JavaScript — 地球密码 · 高中地理高考一轮复习与考前特训
375. [suyouyou302-cmyk/geo-practice-studio](https://github.com/suyouyou302-cmyk/geo-practice-studio) · ★0 · HTML — 手机友好的初中地理教资刷题本，含上海高考地理补充题、答案解析与本地进度记录
376. [sylviechen10-hash/highschool-exam](https://github.com/sylviechen10-hash/highschool-exam) · ★0 · TypeScript — 高考
377. [szt2006/szt2006.github.io](https://github.com/szt2006/szt2006.github.io) · ★0 · HTML — 化学 ver1.1 · 高中学习高考复习站
378. [tanpeiwen1979/social-conflict](https://github.com/tanpeiwen1979/social-conflict) · ★0 · — — 38天背完高考3500词系列 · 第2天 · 社会冲突主题学习包：单词、歌词、AI绘本插画与配套音频
379. [taraharris19850-arch/gaokao-math-app](https://github.com/taraharris19850-arch/gaokao-math-app) · ★0 · JavaScript — 高考数学练习-客户静态站（仅前端）
380. [tawen/100Stc35Wrd](https://github.com/tawen/100Stc35Wrd) · ★0 · — — 俞敏洪《100个句子记完3500个高考单词》全书Markdown整理
381. [Technubela/teaching-skills](https://github.com/Technubela/teaching-skills) · ★0 · Python — Automate high school English score analysis by Gaokao question types. Track class averages and student weak areas across weekly…
382. [Theonlyonesnow/math-kaoyan-papers](https://github.com/Theonlyonesnow/math-kaoyan-papers) · ★0 · Python — 免费开源的数学系考研历年真题库（数学分析 / 高等代数，2010–2026），Markdown + LaTeX 排版，欢迎勘误与补充。
383. [Thestaysky/geography-notes](https://github.com/Thestaysky/geography-notes) · ★0 · — — 高中地理知识整合笔记 第六版 · 体系化 / 流程化 / 全维度
384. [TommyTam2012/gaokao-reading-api](https://github.com/TommyTam2012/gaokao-reading-api) · ★0 · HTML — Helping Gaokao students with Reading and Grammar for their Gaokao Exam
385. [TomSunzzzx/CollegeEntranceExaminationCountdown](https://github.com/TomSunzzzx/CollegeEntranceExaminationCountdown) · ★0 · Python — 一个面向一体机的高考倒计时程序
386. [tony1980/gaokao-review](https://github.com/tony1980/gaokao-review) · ★0 · HTML — 海淀高三物化生复习助手
387. [TOTO-git-q/langpal](https://github.com/TOTO-git-q/langpal) · ★0 · HTML — 糖糖绝密外语私教：和糖糖一起备考外语的桌面 app（托福/雅思/四六级/高考/N1，阅读·听力·口语·复习，JINE 聊天，Live2D 糖糖）
388. [Transmigration-zhou/Senior-High](https://github.com/Transmigration-zhou/Senior-High) · ★0 · — — 高中及高考的资料
389. [TRG-triangle11/exam-simulator](https://github.com/TRG-triangle11/exam-simulator) · ★0 · HTML — 一款高考模拟器，可提供沉浸式倒计时体验
390. [uau9/orange-memory](https://github.com/uau9/orange-memory) · ★0 · JavaScript — 橙子高考背诵助手-六科背诵知识点梳理
391. [uhenie/wordpower2050](https://github.com/uhenie/wordpower2050) · ★0 · HTML — 词力2050 · 高考核心词汇互动闯关
392. [UncleFranco/gaokao-vocab](https://github.com/UncleFranco/gaokao-vocab) · ★0 · HTML — 高中英语单词总结 · UncleFranco Studio
393. [VermilionTao/All-GaoKao-Math-Past-Papers](https://github.com/VermilionTao/All-GaoKao-Math-Past-Papers) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
394. [WangHong-yang/iknow-gaokao-region](https://github.com/WangHong-yang/iknow-gaokao-region) · ★0 · CSS — A region for gaokao examer. Q&A info about HUST
395. [WangQingteng/yanci-gaokao](https://github.com/WangQingteng/yanci-gaokao) · ★0 · JavaScript — 砚词 · 高考英语 3500：纸墨风、离线优先的背单词网页（SRS / 猜词 / 听写 / 战绩卡 / 命令面板）
396. [wangxuan125/-](https://github.com/wangxuan125/-) · ★0 · — — 技能高考刷题系统
397. [wanyuanya/gaokao-math-selfstudy](https://github.com/wanyuanya/gaokao-math-selfstudy) · ★0 · HTML — 高中数学自学系统（全国新高考Ⅰ卷）：老教材学懂+新教材对标+真题验收，单文件电子书+公式速查+方法手册+可安装Skill。Gaokao Math Self-Study System for China New Gaokao I (PEP…
398. [WH0417/Vocabulary-Collection-Tool](https://github.com/WH0417/Vocabulary-Collection-Tool) · ★0 · Python — 面向高考、四六级和考研的Windows 英语选词工具。打开 PDF 或 Word 资料，在阅读时双击生词即可收藏成词卡。支持导出Word、PDF、Markdown 或 CSV，便于收集单词进行背诵
399. [wsy1519450633-afk/cpp-final-review](https://github.com/wsy1519450633-afk/cpp-final-review) · ★0 · JavaScript — C++ 期末背诵清单 · 按教材 16 章整理 73 个考点，附高频筛选、历年真题索引和分章自测。
400. [wwlgter/mathfit-ci](https://github.com/wwlgter/mathfit-ci) · ★0 · Python — 数学刷题 · 华为手表 Lite Wearable 离线题库（未签名包，供自动签名工具/腕连使用）
401. [wwlgter/physfit-ci](https://github.com/wwlgter/physfit-ci) · ★0 · Python — 物理刷题 · 华为手表 HarmonyOS Lite Wearable（中考1500/高考2000，粉色主题）
402. [wxianyu321190/gaokao-vocab](https://github.com/wxianyu321190/gaokao-vocab) · ★0 · — — 高考英语3500词在线背单词助手
403. [xdbzys/gaokao-vocab](https://github.com/xdbzys/gaokao-vocab) · ★0 · HTML — 高考词汇背诵APP
404. [xdbzys/gaokao-vocab-website](https://github.com/xdbzys/gaokao-vocab-website) · ★0 · HTML — 高考英语词汇通 官网
405. [xdbzys/SoloTalk-Optimized](https://github.com/xdbzys/SoloTalk-Optimized) · ★0 · Python — 广东高考/中考英语听说模拟软件 SoloTalk 优化版：CELST 评分引擎重构、18套带出处试题、在线听说练习应用、内存与体积优化
406. [Xeno4396/QiXueGaoKao](https://github.com/Xeno4396/QiXueGaoKao) · ★0 · HTML — A Gaokao application information and consultation service platform specifically designed for Inner Mongolia examinees.
407. [xhrxgr/shuatianci](https://github.com/xhrxgr/shuatianci) · ★0 · JavaScript — 高考英语短文填空穷举题库：按知识点穷举整理题目，每题附标准答案与命题意图分析，支持错题本、收藏与多用户
408. [xiaofei512/word-game](https://github.com/xiaofei512/word-game) · ★0 · JavaScript — 高考背单词学习应用 - React + Vite + 动漫风格UI
409. [xsaddata/gaokao2018](https://github.com/xsaddata/gaokao2018) · ★0 · Shell — 爬取2018年高考试题和答案
410. [xuanyan830/funwords](https://github.com/xuanyan830/funwords) · ★0 · TypeScript — 高考趣味背单词游戏
411. [XWTXwjz/yanqing-quizpack](https://github.com/XWTXwjz/yanqing-quizpack) · ★0 · Python — 砚青学习 App 本地题库扩展包：OpenMOSS/GAOKAO-MM 高考真题 628 题 + 题图，GitHub Actions 构建并通过 Release 分发（不走砚青服务器）
412. [xxxand/beijing-gaokao-chinese-recitation-texts](https://github.com/xxxand/beijing-gaokao-chinese-recitation-texts) · ★0 · — — 北京高考语文背诵篇目整理 · Markdown 格式，共 50 篇（诗歌 32 首、散文 18 篇），便于阅读、检索与背诵复习
413. [yadongmq-glitch/funwords](https://github.com/yadongmq-glitch/funwords) · ★0 · CSS — FunWords 高考趣味背单词 - 像素风格单词学习游戏
414. [yangtaozhuanyongban/chinese-question-bank](https://github.com/yangtaozhuanyongban/chinese-question-bank) · ★0 · TypeScript — 高中语文题库：高考真题、各省模拟题、河北期中期末题的分类检索与考情统计，支持上传试卷资源（React + TypeScript，静态站点）
415. [yangwei251003/manyou-knowledge-comics](https://github.com/yangwei251003/manyou-knowledge-comics) · ★0 · JavaScript — 广东2027届五科一轮复习：26册114章原创提要、ImageGen漫画、公式条件、科学交互与方法路线（教审待进行）
416. [Yangxijianking/gaokao_review](https://github.com/Yangxijianking/gaokao_review) · ★0 · — — 刷题复习
417. [yccyc114514/daily-math-papers](https://github.com/yccyc114514/daily-math-papers) · ★0 · — — 高考卷格式综合难题卷 PDF（高等数学·线性代数），每日一期
418. [ycfywy/Code2Exam](https://github.com/ycfywy/Code2Exam) · ★0 · HTML — 将代码库自动组织成高考试卷 @做题蛆的终极幻想
419. [yichen-sir/FUNWORD](https://github.com/yichen-sir/FUNWORD) · ★0 · TypeScript — funword-- 高考趣味背单词应用
420. [yjw94ss/gaokao-math](https://github.com/yjw94ss/gaokao-math) · ★0 · JavaScript — 面向高三学生的数学学习网页：知识要点梳理、典型例题讲解、练习与答案解析、错题整理，适配手机与电脑
421. [yuxin64/architecture-exam-practice](https://github.com/yuxin64/architecture-exam-practice) · ★0 · HTML — 建築師高考歷屆試題線上練習｜110–114 年題庫
422. [ywong2018/ArtGuide](https://github.com/ywong2018/ArtGuide) · ★0 · HTML — 美术高考资料
423. [yzzqwd/gaokao](https://github.com/yzzqwd/gaokao) · ★0 · JavaScript — 江苏高考知识点 · 数学、物理、化学学习网站
424. [Z0cc/3plusNotes](https://github.com/Z0cc/3plusNotes) · ★0 · JavaScript — 3+Notes · 广东 3+证书高职高考学习笔记与交互式数学图解
425. [zaisleep/WordSpell](https://github.com/zaisleep/WordSpell) · ★0 · Python — 不给选项，只给意思：纯键盘拼写出单词的英语记忆桌面软件｜考研/高考/雅思词库 · 遗忘曲线复习 · 一键自动更新
426. [zcheggg-jpg/vocab-trainer](https://github.com/zcheggg-jpg/vocab-trainer) · ★0 · Python — 命令行背单词工具:按艾宾浩斯遗忘曲线安排复习,内置高考高频词 / CLI vocab trainer with spaced repetition (Ebbinghaus)
427. [ze886/gaokao-math](https://github.com/ze886/gaokao-math) · ★0 · TypeScript — 高考数学分类与预测系统 - 基于近五年全国高考数学真题的知识点分类、趋势分析与出题概率预测
428. [Zenythos/gaokao-hard-problems](https://github.com/Zenythos/gaokao-hard-problems) · ★0 · HTML — 每日一题：高考难题的多解法完整解析（数学/物理/化学轮换）
429. [zhan-py/rootine](https://github.com/zhan-py/rootine) · ★0 · JavaScript — 词根背单词 · 高考3500词，配词根分解与西/法语同源对比
430. [zhang-ying-lu/gaokao-wenyanwen](https://github.com/zhang-ying-lu/gaokao-wenyanwen) · ★0 · HTML — Gaokao classical-Chinese review site: texts, quizzes, vocab, syntax, and poems
431. [Zhangjiayi-momo/pixel-word-farm](https://github.com/Zhangjiayi-momo/pixel-word-farm) · ★0 · JavaScript — 像素词汇农场：教师主控的高考词汇互动课堂
432. [ZhangYixuan-in-BUPT/gaokao-oral-exam](https://github.com/ZhangYixuan-in-BUPT/gaokao-oral-exam) · ★0 · JavaScript — 高考口试模拟系统，Cloudflare Worker边缘计算
433. [zhangyuzhangyu233/cet4-review](https://github.com/zhangyuzhangyu233/cet4-review) · ★0 · HTML — 《四级冲刺手账 · 小克伴学》14天极速备考、312真题高频词带背、6套2023-2026历年真题全卷与7套60fps交互动画（日系实体活页手账风）
434. [zhcosin/gaokao-math-questions](https://github.com/zhcosin/gaokao-math-questions) · ★0 · TeX — 每年高考数学试题选析，网友社区版。
435. [zhentiku/zhentiku.github.io](https://github.com/zhentiku/zhentiku.github.io) · ★0 · — — 中考、高考、英语四六级、考研等各类考试真题题库
436. [zhshy/workbuddy-skills](https://github.com/zhshy/workbuddy-skills) · ★0 · HTML — WorkBuddy 技能合集：读书工具、旅游攻略、高考真题获取
437. [zhuzi2633/gd-exam-practice](https://github.com/zhuzi2633/gd-exam-practice) · ★0 · HTML — 广东高考历史/数学练习系统（离线 PWA）
438. [zimai233/china-exam-countdown](https://github.com/zimai233/china-exam-countdown) · ★0 · HTML — 考程 · 中国考试倒数日：高考/考研/公务员/四六级/CPA/法考等 60+ 场考试倒计时，按临近排序、循环滚动、支持收藏与自定义（Tally 主题单文件应用）
439. [Zlighttt/wenyan-practice](https://github.com/Zlighttt/wenyan-practice) · ★0 · HTML — 高考课内文言文实词与句式复习
440. [zlx6861-code/GaoKaoQuestionBank](https://github.com/zlx6861-code/GaoKaoQuestionBank) · ★0 · — — 2027 高考在线题库：历年高考与联考真题，按卷分组，App 在线更新
441. [zrx-11/gaokao-math](https://github.com/zrx-11/gaokao-math) · ★0 · HTML — 1952-2026高考数学真题库 + 从零推导导数教学
442. [zwzzwz12138/-3500-](https://github.com/zwzzwz12138/-3500-) · ★0 · — — 获课：caoxingit.cn/37457/顾斐高中英语斐然英语突破高考必背词汇3500（完结）
443. [zwzzwz12138/x-3500-](https://github.com/zwzzwz12138/x-3500-) · ★0 · — — 获课：caoxingit.cn/37457/顾斐高中英语斐然英语突破高考必背词汇3500（完结）
444. [zyt4617turbo-beep/before-test-keep-going](https://github.com/zyt4617turbo-beep/before-test-keep-going) · ★0 · JavaScript — 一张摊开的高考化学试卷，就是这座立体跑酷场。小球在方程式、答题横线与橡皮尺子之间腾跃，收集散落各处的字母，最终在卷末 E 区拼出 KEEP GOING——推开门，踏进下一段旅程。
445. [ZZC1111111111/zhikao-study](https://github.com/ZZC1111111111/zhikao-study) · ★0 · HTML — 职教高考刷题 · 信息技术 / 电工电子

## 3. AI 应用 / Skill / Agent / 智能辅导

1. [maxingan2412/MathInsight](https://github.com/maxingan2412/MathInsight) · ★349 · Python — 数鉴：高中数学智能学情分析与个性化辅导系统，含高考真题库、Rasch 模型与梯度组卷
2. [DxAThing/Gaokao-Math-Problems-Compilation](https://github.com/DxAThing/Gaokao-Math-Problems-Compilation) · ★205 · TeX — 1952–2026 高考数学 LaTeX/TikZ 语料与构建流水线，含 777 套试卷、16,321 道题
3. [nanfeng081/ShiJieMath](https://github.com/nanfeng081/ShiJieMath) · ★191 · HTML — 拾阶数学：免费离线、无广告的高中数学互动教材，面向 2027 新高考全国Ⅰ卷
4. [flysheep-ai/education-skills](https://github.com/flysheep-ai/education-skills) · ★141 · Shell — 教育类 Claude Code Skills 集合，含教学辅导与学习支持工具
5. [XiaoYangTech/ListextEditor](https://github.com/XiaoYangTech/ListextEditor) · ★75 · JavaScript — 《亿方听力大师》是由亿方运维开发组开发的跨平台听力材料编辑与合成工具，采用微软自然语音引擎，发音自然无机械感，会搭积木就能制作听力材料，同类软件全网第一且对标大厂，功能全面超越一某作业，科某某飞，某某听力制作专家等同类软件，相较于同类工具更现代化、可视化…
6. [Binkic/Reciter](https://github.com/Binkic/Reciter) · ★73 · Python — 高考古诗文默写结构化题库
7. [lifefloating/gaokao-vault](https://github.com/lifefloating/gaokao-vault) · ★40 · Python — 使用 scrapling 抓取阳光高考等网站数据的高考数据仓库
8. [daligao/awesome-gaokao](https://github.com/daligao/awesome-gaokao) · ★25 · — — 高考备考资源精选：开源工具、题库与 AI 资源列表
9. [Weichenleeeee123/oh-my-chinese-teacher](https://github.com/Weichenleeeee123/oh-my-chinese-teacher) · ★16 · — — 语文老师.skill · 高考作文教练 | 审题·提纲·范文·批改·限时训练 · 基于三立审题法+五句一段法+60+感动中国人物库 · 让 Claude 变身一位真正的高三语文老师
10. [mo9652962-ai/english-multiple-choice-practice-machine](https://github.com/mo9652962-ai/english-multiple-choice-practice-machine) · ★14 · Python — 面向考研/四六级/高考的 Local-First 离线英语客观题刷题工作台：东方水墨美学 × 3D 认知雷达图，内置 FSRS 算法与 7,959 词核心库
11. [shenquan520/reading-analysis](https://github.com/shenquan520/reading-analysis) · ★14 · Python — AI reading-analysis skill for English exams (Gaokao / CET-4/6 / Kaoyan): question-type mapping, 10-class distractor taxonomy…
12. [Zenglian990/AI_Tutor_Release](https://github.com/Zenglian990/AI_Tutor_Release) · ★12 · JavaScript — AI 智慧私教 (K-12 / 1-12年级全学段) · 开源 RAG AI 智能私教与中高考闭环提分系统 (Gemini 3 · 39,335道真题 · FSRS科学记忆)
13. [lkywill/Skills_high-school-math](https://github.com/lkywill/Skills_high-school-math) · ★11 · Python — solve-high-school-math 是面向中国高中数学与高考范围的 Agent Skill, 它用于解答高中数学题，同时输出符合高考书写要求的答案。
14. [KaguraNanaga/study-tracker](https://github.com/KaguraNanaga/study-tracker) · ★10 · JavaScript — 通用考试备考错题追踪 OpenClaw Skill — GRE 雅思 考研 注会 高考，自由标签，词库积累
15. [X-RayLuan/Openclaw-Study-Coach](https://github.com/X-RayLuan/Openclaw-Study-Coach) · ★10 · Shell — 🎓 K-12 AI 辅导员 skill 包 · 语数英 + 物化生 + 史地政 全覆盖 · 学段自适应 (1-12) · 含家长 Playbook (3 分钟亲子活动) · Claude Code / Codex / OpenClaw / 飞书 兼容 ·…
16. [c4Ps080601/gaokao-essay-grader](https://github.com/c4Ps080601/gaokao-essay-grader) · ★9 · JavaScript — 一个面向高考生的英语续写批改软件，经验源于浙江头部高中的真实考试和考场阅卷，解决你在练习续写过后的批改、整理、归因的问题；支持照片识别、作文评分、错误分析、润色参考及报告导出；可以配置各家模型API。An AI English…
17. [lin-mo-han/english-vocabulary-master](https://github.com/lin-mo-han/english-vocabulary-master) · ★9 · PHP — 专为高中生设计的英语词汇学习平台，针对高考3500词汇。集成AI智能分析、数据驱动学习和个性化错题管理，让词汇学习更高效、更智能。由南平高级中学林默涵独立开发的教育工具。
18. [ztword/gaokao-volunteer-skill](https://github.com/ztword/gaokao-volunteer-skill) · ★9 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
19. [yulaoshizuikeai/Biology-Note](https://github.com/yulaoshizuikeai/Biology-Note) · ★8 · Vue — 高考生物知识库 (Yulaoshizuikeai's Biology Note) — 基于人教版高中生物教材，覆盖 16 大核心板块的免费高中生物知识库
20. [yulaoshizuikeai/English-Note](https://github.com/yulaoshizuikeai/English-Note) · ★8 · Vue — 高考英语语法知识库 - 基于外研版与人教版高中英语教材的高考英语语法知识体系与复习指南
21. [goodniuniu/2028-gaokao-knowledge-base](https://github.com/goodniuniu/2028-gaokao-knowledge-base) · ★7 · HTML — 2028广东新高考六科学习知识库 - 数学/语文/英语/物理/化学/生物
22. [ttzc/gaokao_rag](https://github.com/ttzc/gaokao_rag) · ★7 · Python — 高考数学 RAG 备考知识库：动态知识树、错题管理与周报
23. [tubban1/fde.fan](https://github.com/tubban1/fde.fan) · ★7 · HTML — 🌐 垂直领域 AI Agent 矩阵与数据处理枢纽 | Astro 5 + React 19 Multi-Agent Portal (Gaokao Planning, Business Diagnosis, WorldCup Simulation &…
24. [C3H3-AI/vocab-wordbank](https://github.com/C3H3-AI/vocab-wordbank) · ★6 · Python — 英语词汇词库大全 — 小学/中考/高考/CET-4/CET-6/考研/IELTS/TOEFL/GRE
25. [laoshuikaixue/gaokao-3100-wordlist](https://github.com/laoshuikaixue/gaokao-3100-wordlist) · ★6 · Python — 本项目以教育部《普通高中英语课程标准（2017年版2025年修订）》附录2为最高依据，整理维护高中英语3100词表、2025差异版、2026正式版及配套乱序/默写资料
26. [XiaoMaoHappy/GAOKAO-Shanghai-English-Listening](https://github.com/XiaoMaoHappy/GAOKAO-Shanghai-English-Listening) · ★6 · Python — 『聪耳慧听』 —— 上海高考外语听说测试 英语听力模拟 （非官方软件 仅供个人练习与技术交流使用）
27. [Deng-Shiqi/gaokao-diagnostic-coach](https://github.com/Deng-Shiqi/gaokao-diagnostic-coach) · ★5 · Python — 基于近十年高考趋势与学生反馈，诊断薄弱板块并生成个性化提分方案的 Agent Skill。
28. [gonel1212/gaokao-writing-skill](https://github.com/gonel1212/gaokao-writing-skill) · ★5 · Python — 高考满分作文写作Skill
29. [Zeke118/gaokao-agent](https://github.com/Zeke118/gaokao-agent) · ★5 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
30. [ZhangYixuan-in-BUPT/gaokao-english-paper-system](https://github.com/ZhangYixuan-in-BUPT/gaokao-english-paper-system) · ★5 · Python — 高考英语智能组卷系统，Flask+python-docx，233套真题数据库
31. [daichengze35-design/PaperShore](https://github.com/daichengze35-design/PaperShore) · ★4 · JavaScript — 整合近20年高考真题与各学校模考试题，对其作模块化整理，为学生提供便捷复习指导，为教师提供组卷便利
32. [Dew-kissed-Lily/gaokao_tutor](https://github.com/Dew-kissed-Lily/gaokao_tutor) · ★4 · — — 高考辅导Agent：基于 LangGraph 的多智能体框架，集成情感识别、RAG 试卷检索与个性化学习规划，为学生提供全方位的智能助学体验。
33. [MelanthaCode/english-reading-analysis](https://github.com/MelanthaCode/english-reading-analysis) · ★4 · JavaScript — 把英语试卷丢给 AI，输出可打印的中文解析。Agent Skill (SKILL.md): English passages & exam papers → Chinese translation, bilingual Q&A with answers…
34. [paperzym/whk](https://github.com/paperzym/whk) · ★4 · HTML — 你将接手一个特殊的班级：6位刚刚从信息学奥赛赛场“退役”回归的学生。他们曾经是能在Linux终端下指点江山的大神，但现在，面对物理的受力分析、生物的遗传概率和语文的文言文默写，他们成了需要你悉心指导的“whk小白”。…
35. [Peter1384345/high-school-knowledge-hub](https://github.com/Peter1384345/high-school-knowledge-hub) · ★4 · HTML — 高中全科知识库 · 语数英物化生重点难点考点（单文件网页版）
36. [seriousplay/math-tutor](https://github.com/seriousplay/math-tutor) · ★4 · TypeScript — 高考数学冲刺学习App
37. [weibaohui/dsh-gaokao](https://github.com/weibaohui/dsh-gaokao) · ★4 · JavaScript — dsh 插件 · 梦回高三：桌面小黑板高考倒计时（双击收成竖条），AI 干活时随机抽背知识点卡；Markdown 开放知识卡框架——按 学科/分类 放 md 即自动加载，支持关联跳转/收藏/重点学科/导入自己的知识库。
38. [YucongDuan/DIKWP-AI-Gaokao-ChoiceLab-2026-V3](https://github.com/YucongDuan/DIKWP-AI-Gaokao-ChoiceLab-2026-V3) · ★4 · — — A standalone, offline-first, open-source reference system for Chinese Gaokao candidates and parents choosing AI-related majors…
39. [aaronkiss/Deep-Learning-with-Python-STUDY-NOTE](https://github.com/aaronkiss/Deep-Learning-with-Python-STUDY-NOTE) · ★3 · Jupyter Notebook — 这是鄙人学习Python和深度学习的学习笔记。作为一个大龄文科生+艺术生，曾经高考数学没过60分的小白，我争取实现人工智能学习的入门。
40. [aeilot/EnglishCatAI](https://github.com/aeilot/EnglishCatAI) · ★3 · JavaScript — A WeChat Mini Program designed for Gaokao Writing & Speaking practice | Powered by DeepSeek V3 API
41. [dc236621911/GZ-video](https://github.com/dc236621911/GZ-video) · ★3 · C++ — 四川省高考视频标准化命名、视频质量智能检测软件
42. [EagleFandel/shanghai-gaokao-english-os](https://github.com/EagleFandel/shanghai-gaokao-english-os) · ★3 · TypeScript — 上海高考英语解题操作系统与本地优先训练工作台
43. [echo84-wei/gaokao-math-physics-tutor](https://github.com/echo84-wei/gaokao-math-physics-tutor) · ★3 · — — 广州高中数学物理AI辅导助教 — 新高考全国卷·高一·物化生·A版教材
44. [gaofred/fredgao-exam-vocab-redevelopment](https://github.com/gaofred/fredgao-exam-vocab-redevelopment) · ★3 · Python — 高中英语整卷二次开发：把考完的卷子拆成词汇、短语、句式、篇级改造四层，产出师生两版讲义
45. [lbyh0116/write-chinese-exam-essays](https://github.com/lbyh0116/write-chinese-exam-essays) · ★3 · — — 中文考场议论文写作 Skill：从材料提炼立意与论证层次，保留高中生文气，减少套话与机械对举 | A skill for writing Chinese high-school exam argumentative essays (材料议论文)
46. [LuYanghao-whaat/chinese-i-love-you](https://github.com/LuYanghao-whaat/chinese-i-love-you) · ★3 · — — 也许是最好用的高考议论文写作教练 Skill（gaokao-zuowen-coach）
47. [mzh0110-ane/gaokao-papers-web](https://github.com/mzh0110-ane/gaokao-papers-web) · ★3 · Python — 高中数理化出卷助手：Flask 教师工作台、智能助教、手写分析与物理化学动态工作流（仅源码）
48. [QSMX816/highscore-essayist](https://github.com/QSMX816/highscore-essayist) · ★3 · — — 上海高考一二模高分作文（一类文）风格 Skill：思辨作文写作与升格诊断，适配 opencode / Claude Code
49. [wangzhaoxu392-boop/gaokao-math-agent](https://github.com/wangzhaoxu392-boop/gaokao-math-agent) · ★3 · Python — 高考数学一体化Agent：基于LangGraph + 本地Ollama的解题/知识库/批量批改/真题教研智能体
50. [Y-NewMoon/ai-multi-role-agent](https://github.com/Y-NewMoon/ai-multi-role-agent) · ★3 · Python — 基于 LangGraph + FastAPI + PostgreSQL/pgvector 的 AI 升学决策咨询演示：把原多角色对话引擎包装成面向考生/家长的咨询台。高考侧 4 位方向专家（文化 / 体育 / 艺术 / 批次政策），接入 山东…
51. [yja2576/mcp-server-gaokao](https://github.com/yja2576/mcp-server-gaokao) · ★3 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
52. [zimai233/dsh-exam-countdown](https://github.com/zimai233/dsh-exam-countdown) · ★3 · JavaScript — Chinese exam countdown for DeepSeek Harness. Query 64 built-in exams (gaokao, kaoyan, civil service, CET-4/6, CPA, bar exam...)…
53. [Atlas-did/Moirca](https://github.com/Atlas-did/Moirca) · ★2 · TypeScript — AI-powered college application advisor for Chinese Gaokao — 7-agent multi-perspective analysis, Zhang Xuefeng framework…
54. [bcm988/Yantai-AI-Powered-Composition-Scoring-System](https://github.com/bcm988/Yantai-AI-Powered-Composition-Scoring-System) · ★2 · Python — 近年来LLM逐渐参与到高中大型考试乃至高考的评分工作当中，而语文学科作为LLM比较擅长的领域，自然成为了AI改卷的试验田。这一变动引发了各界的热烈讨论，其中就有作文评分准确度的问题。在过去，书写常常被作为一篇作文评分的重要依据…
55. [Byebyecandy/gaokao-travel-assistant-skill](https://github.com/Byebyecandy/gaokao-travel-assistant-skill) · ★2 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
56. [Calvingen3/gaokao-volunteer-advisor-skill](https://github.com/Calvingen3/gaokao-volunteer-advisor-skill) · ★2 · — — Local agent skill for Gaokao volunteer advising workflows
57. [clara-zcy/interactive-math-visualizer](https://github.com/clara-zcy/interactive-math-visualizer) · ★2 · Python — Interactive single-file SVG demos for high-school math · 高中数学可拖可转的交互演示（也是 AI Skill）
58. [cssrwrwk/jiangsu-gaokao-exam-paper-skill](https://github.com/cssrwrwk/jiangsu-gaokao-exam-paper-skill) · ★2 · JavaScript — The agent skill to generate free simulate gaokao exam paper.
59. [DHR660/gk-listening](https://github.com/DHR660/gk-listening) · ★2 · HTML — 高考英语听力机考仿真练习系统：37 套题库（17 真题 + 20 模拟）+ 740 段音频，纸质听力书可导入、支持 AI 配音；本地运行、零依赖、全离线
60. [flysheep-ai/pacer-ai](https://github.com/flysheep-ai/pacer-ai) · ★2 · Python — Multi-agent AI study companion for Chinese Gaokao students — homeroom, subject teacher and mood companion share one continuous…
61. [foxmile/chaojijuan](https://github.com/foxmile/chaojijuan) · ★2 · HTML — 把一篇英文文章变成一套可直接打印的中考/高考等标准化考试试卷的英语教学包,给 AI Agent(WorkBuddy / Claude Code 等)用的 Skill。 贴一篇文章,出三件套:研读笔记 + 学生卷 + 教师解析册。浏览器打开即可打印,A4…
62. [liubaijun777-ship-it/gaokao-english-item-writing-skill](https://github.com/liubaijun777-ship-it/gaokao-english-item-writing-skill) · ★2 · Python — Claude Code skill for high school English exam item writing (高考英语模考命题), distilled from 66 research articles by Tang Bangshun (唐邦顺)
63. [Liujy6669/ai-english-tutor](https://github.com/Liujy6669/ai-english-tutor) · ★2 · Python — 刘老师 · AI 英语私教｜面向上海高三英语的 Windows 桌面软件：本地 RAG 资料检索 + 4B 小模型，12 个高考题型分区、39 节互动语法课、抽词/默写/僻义/译练，原生 Qt 界面，资料不出本机。
64. [MuKunZiAI/college_entrance_ai](https://github.com/MuKunZiAI/college_entrance_ai) · ★2 · Python — 高考信息查询智能助手
65. [pangyueming/ShuYue](https://github.com/pangyueming/ShuYue) · ★2 · Python — ShuYue - AI-driven math bridging platform for Sino-foreign joint universities (BUPT-QMUL, Gaokao to English-medium university…
66. [sage-jpg/Weardict-gaokao-](https://github.com/sage-jpg/Weardict-gaokao-) · ★2 · JavaScript — 华为轻智能手表离线英语词典 · 高考词汇（腕上词典衍生，非商业）
67. [subejsb7002/AIassistant-for-Englishlearning](https://github.com/subejsb7002/AIassistant-for-Englishlearning) · ★2 · JavaScript — An AI-powered English writing assistant for grammar, spelling, and usage checking, text improvement, and TOEFL and Gaokao…
68. [wuxuanyou55-ai/OpenClaw-Gaokao-Math](https://github.com/wuxuanyou55-ai/OpenClaw-Gaokao-Math) · ★2 · — — 高考数学游戏化闯关系统，OpenClaw专用技能
69. [zhuuujh/WJXSAT_ShanghaiGaoKaoPhysicsExamSkill-skill](https://github.com/zhuuujh/WJXSAT_ShanghaiGaoKaoPhysicsExamSkill-skill) · ★2 · Python — 上海物理等级考智能命题工具。基于对2023–2026年上海68+套各区模拟卷和真题的深度学习，严格遵循《普通高中物理课程标准（2025年修订）》和沪科版教材体系，自动生成符合上海物理等级考风格的高质量试题。支持LaTeX编译输出PDF，包含参考答案…
70. [zxs007000/gaokao-system](https://github.com/zxs007000/gaokao-system) · ★2 · Python — Gaokao Volunteer Analysis Platform - AI-powered college application assistant
71. [at3623/dsh-vocab-review](https://github.com/at3623/dsh-vocab-review) · ★1 · JavaScript — 上传划线单词表图片 → 提取划线词；上传无划线文章图片 → 按考试（高考/CET-4/6/考研）挑高频考点词。三档判定 + 插件复核、难度因子、薄弱词本可导出 CSV/JSON/Anki、近 7 天趋势与诊断、每日限额、到期提醒，以及零依赖的内置 QQ…
72. [AzoteGwei/26T19](https://github.com/AzoteGwei/26T19) · ★1 · Lean — 2026 年新高考一卷数学 T19 的 Lean4 证明，全部由 LLM 完成。
73. [b8n7hrptt5-wq/high-school-notes](https://github.com/b8n7hrptt5-wq/high-school-notes) · ★1 · — — 高中九科知识库：716 课正文 + 5176 张知识点卡（282 万汉字）、48 册 A4 讲义（3920 页）、10135 张 Anki 闪卡
74. [bennix/HighChem](https://github.com/bennix/HighChem) · ★1 · TypeScript — 高中化学 AI 学伴 (HighChem) — 沪科版高中化学桌面学习台：五册教材精读、知识图谱、3D 分子、RAG 问答与高考双模型出题判分
75. [bulagedidan0124-cell/shanghai-gaokao-map](https://github.com/bulagedidan0124-cell/shanghai-gaokao-map) · ★1 · CSS — 上海高考与美术艺考升学坐标计算器
76. [c4Ps080601/Gaokao_essay_grader_Android](https://github.com/c4Ps080601/Gaokao_essay_grader_Android) · ★1 · JavaScript — 一个面向高考生的英语续写批改软件，经验源于浙江头部高中的真实考试和考场阅卷，解决你在练习续写过后的批改、整理、归因的问题；支持照片识别、作文评分、错误分析、润色参考及报告导出；可以配置各家模型API。An AI English…
77. [cheennss234-sys/Beijing-Gaokao-English](https://github.com/cheennss234-sys/Beijing-Gaokao-English) · ★1 · Python — 私人备考北京高考英语的知识库
78. [chenliang613/gaokao](https://github.com/chenliang613/gaokao) · ★1 · HTML — AI support learning
79. [chipfighter/gaokao_tutor](https://github.com/chipfighter/gaokao_tutor) · ★1 · Python — 高考辅导Agent：基于 LangGraph 的多智能体框架，集成情感识别、RAG 试卷检索与个性化学习规划，为学生提供全方位的智能助学体验。
80. [crcnini/gaokao-agent](https://github.com/crcnini/gaokao-agent) · ★1 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
81. [CSUDerrick/gaokao-english-docx-pipeline](https://github.com/CSUDerrick/gaokao-english-docx-pipeline) · ★1 · Python — # Gaokao English DOCX Pipeline AI-powered pipeline for processing Gaokao English exam papers. 高考英语试卷自动处理流水线，支持试题提取、评分筛选、AI增强、讲义生成。
82. [EricTwins/shanghai-math-map](https://github.com/EricTwins/shanghai-math-map) · ★1 · HTML — 上海高中数学初高中衔接知识地图：高考重点、核心公式、方法与易错点
83. [feeuoo/CK12-skills](https://github.com/feeuoo/CK12-skills) · ★1 · HTML — CK12 学生自主学习与 AI 辅导｜小学、初中、普通高中 · 拍题追问、错题复测、高考九科练习与教材页码检索
84. [Galaxy-hub567/ai-stem-learning-platform](https://github.com/Galaxy-hub567/ai-stem-learning-platform) · ★1 · TypeScript — Orrery（知序学堂）— 高中数理化交互动态仿真（导数动态切线 / 洛伦兹力 RK4 轨迹 / 3D 分子构型 + SymPy 科学验算）与分省个性化 AI 学习测验平台
85. [guorentao/SmartGaokaoPastPapers](https://github.com/guorentao/SmartGaokaoPastPapers) · ★1 · Python — 高考真题智能题库：知识图谱 + 2010-2022 九科真题 2653 道 + 学情诊断与巩固卷 + 试卷下载（含小学 1-6 年级题库）
86. [haohaomeimei2025-gif/agi-co-evolution](https://github.com/haohaomeimei2025-gif/agi-co-evolution) · ★1 · HTML — 一套由全国各行各业一线伙伴共创共建、面向中小学亲子独立人格塑造与 AI 共同进化的实践体系。从不反对高考，反对的是只有高考的人生。欢迎寻找长期靠谱事业、共同成长的同行主理人加入。
87. [hipower-ender/Gaokao-MathTutor](https://github.com/hipower-ender/Gaokao-MathTutor) · ★1 · Python — An openSource education agent for all the GaoKao students who can have their private tutor by bringing their DeepSeek API keys…
88. [Huan-online/vocab-poster](https://github.com/Huan-online/vocab-poster) · ★1 · Python — 单词分析海报生成器 + 可复用的 agent skill：输入一个单词 → 可编辑的多栏单词知识海报（音标/词族/搭配/辨析/易错/高考例句），单文件离线、可打印可导出，附无头 #selftest 自检。EN: an agent skill for…
89. [hvrrgfe/wuxianti](https://github.com/hvrrgfe/wuxianti) · ★1 · JavaScript — 无限题 · 针对福建高考的自动出题刷题App（参数化出题引擎|错题反哺|试卷生成|学情|知识图谱|AI辅导），全部免费
90. [innovpulse07/beibei-english-learning053527](https://github.com/innovpulse07/beibei-english-learning053527) · ★1 · HTML — 背呗 —— 一个轻量级、可离线使用的智能背单词工具。支持间隔重复复习（艾宾浩斯曲线）、AI 语段生成（集成 DeepSeek/GLM）、有道/MyMemory 双语释义、熟词生义与易错易混对比等功能。所有数据本地存储，无需注册登录。可自定义每日学习上限…
91. [kevinyang11101gg/jiOYYZMV](https://github.com/kevinyang11101gg/jiOYYZMV) · ★1 · — — 基于SSM框架的电力考试系统，主要针对电力行业从业人员提供在线考试服务。核心功能包括题库管理、在线考试、成绩统计及分析等。系统能有效解决电力行业考试管理繁琐、效率低下的问题，实现考试流程的自动化、智能化，提高考试工作的质量和效率。通过该系统…
92. [kfclizzy/gaokao-consultation-skills](https://github.com/kfclizzy/gaokao-consultation-skills) · ★1 · — — 高考咨询师 AI 技能：初访资料整理、咨询准备与省份年度高考政策资料维护，附安装说明和使用示例。
93. [Lazyepear/MoPingEssay-SKILLS](https://github.com/Lazyepear/MoPingEssay-SKILLS) · ★1 · Python — 墨评 Essay · 面向高中英语老师的 Agent 原生作文批改技能 v1.0：答题卡读图、高考/6+1、创新模式、试改与 PDF 报告，兼容 WorkBuddy / Trae / DeepSeek Harness。
94. [lny178/exam-ai-workbench](https://github.com/lny178/exam-ai-workbench) · ★1 · Java — 面向高考真题场景的 AI 学习工作台：智能组卷出题、拍照判题（OCR）、智能评测报告、AI 答疑与官网政策检索。Java 21 / Spring Boot 3.5 + LangChain4j RAG 混合检索 + SSE + Redis 会话上下文…
95. [longziyi9/HS-Chinese-Context-Based-Dictation-Exam-Q-Generator](https://github.com/longziyi9/HS-Chinese-Context-Based-Dictation-Exam-Q-Generator) · ★1 · Python — 这是一个基于Python的高中语文情境式默写题目自动生成工具，专门为语文教师和教育教学工作者设计。该工具能够自动分析古文篇章，生成符合高考要求的情境式默写题目，并输出格式规范的Word文档。
96. [maybe-qy/study-tracker](https://github.com/maybe-qy/study-tracker) · ★1 · Python — 高考学业追踪与等效分计算工具 — 多种方法自动换算高考等效分，趋势分析，HTML报告生成 | Gaokao score tracking & equivalent score calculator
97. [mengqi-Su/gaokao-english-grader](https://github.com/mengqi-Su/gaokao-english-grader) · ★1 · — — a skill that helps you correct your English test written compositions
98. [mianyoubiaoqing/Gaokao-Master](https://github.com/mianyoubiaoqing/Gaokao-Master) · ★1 · Python — Local AI tutor and knowledge-base agent for Gaokao preparation
99. [Nanji-Huaji/AI-Gaokao-2025](https://github.com/Nanji-Huaji/AI-Gaokao-2025) · ★1 · Python — 2025年高考数学全国一卷，AI作答、AI评估
100. [NickScherbakov/lovebearing-series](https://github.com/NickScherbakov/lovebearing-series) · ★1 · — — 充滿愛意 (lovebearing - series about together way to GaoKao success)
101. [Nikki-234/class-english-dashboard](https://github.com/Nikki-234/class-english-dashboard) · ★1 · HTML — 高中英语班级学情仪表盘 · 单文件 HTML 可编辑网页 · 教师可直接修改成绩并追踪每个学生的学习进度 · Class English Learning Dashboard
102. [ninirobot/Gaokao-listening-splitter](https://github.com/ninirobot/Gaokao-listening-splitter) · ★1 · Python — 高考英语听力真题自动切分工具 · 纯代码实现，不借助 AI，本地运行不联网 按波形结构自动切分高考英语听力 MP3（D01–D10），每段只留第一遍 Split Gaokao English listening audio into segments —…
103. [Nu11-404/study-agent](https://github.com/Nu11-404/study-agent) · ★1 · Python — Study集 · 江苏新高考理科多模态 AI 学习智能体（错题整理、知识点沉淀与交互式 HTML/PPT 教学）
104. [otis-go/gaokao-multi-agents](https://github.com/otis-go/gaokao-multi-agents) · ★1 · Python — Multi-agent system for Gaokao-oriented workflows
105. [QZDH-Your-AI-study-assistant/CogniEnsemble-Gaokao-Data](https://github.com/QZDH-Your-AI-study-assistant/CogniEnsemble-Gaokao-Data) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
106. [realmorro369-arch/ChineseExam](https://github.com/realmorro369-arch/ChineseExam) · ★1 · JavaScript — 青衿默写 · 新高考60篇必背古诗文（version1）
107. [ROM4n2/WooStudy](https://github.com/ROM4n2/WooStudy) · ★1 · Vue — 高中物理 AI 助学平台 High School Physics AI Learning Assistance Platform
108. [sbw51898-beep/gaokao-volunteer-agent](https://github.com/sbw51898-beep/gaokao-volunteer-agent) · ★1 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
109. [SCurrya/ai-gaokao-bp-expert](https://github.com/SCurrya/ai-gaokao-bp-expert) · ★1 · Python — Multi-agent gaokao planning demo with audit trace, expert supplement, and rule-aware workflow.
110. [shengdabai/Gaokao-Study-Materials](https://github.com/shengdabai/Gaokao-Study-Materials) · ★1 · TypeScript — AI 高考备考助手：拍照解题、知识库搜索、备考资料库、错题本，一站式陪你冲刺高考
111. [ShenShangUtopia/jianwei](https://github.com/ShenShangUtopia/jianwei) · ★1 · — — 见微 · 高考学习舱 — Windows desktop study app for the Gaokao: 206 past-paper walkthroughs, 67 interactive science labs, AI problem…
112. [shuoyoung/focus-countdown-ai](https://github.com/shuoyoung/focus-countdown-ai) · ★1 · TypeScript — 中考/高考桌面倒计时
113. [slz123324/university-chemistry-skill](https://github.com/slz123324/university-chemistry-skill) · ★1 · Python — 面向高考与本科化学的可复查解题 Skill（CC BY-NC-SA 4.0）
114. [soloduist-pixiv/English-Practical-Writing](https://github.com/soloduist-pixiv/English-Practical-Writing) · ★1 · — — Agent skill (SKILL.md) for scoring and writing Chinese Gaokao English 小作文. Works with Claude Code, Codex, Cursor, DeepSeek…
115. [swdiiler/gaokao-major-ai](https://github.com/swdiiler/gaokao-major-ai) · ★1 · HTML — 2026 高考本科专业 AI 替代风险 + 就业率分析
116. [sztomyu/gaokao-ai-trainer](https://github.com/sztomyu/gaokao-ai-trainer) · ★1 · Python — A Gaokao (gaokao true Examination) training system with two roles: teacher and student
117. [tomot-ch/tianjin-geo-skill](https://github.com/tomot-ch/tianjin-geo-skill) · ★1 · — — 天津高考地理辅导&讲题skill，让ai讲题更精准、更口语化、易于理解
118. [wangshangdian/gaokao-physics-chemistry-md](https://github.com/wangshangdian/gaokao-physics-chemistry-md) · ★1 · HTML — 高考物理、化学真题大模型可读 Markdown 题库（2016–2022、2024–2026，含题目、解析和题图）
119. [windyskymathstree/regress-textbook-zhixueban-riyu-lhr-jxl](https://github.com/windyskymathstree/regress-textbook-zhixueban-riyu-lhr-jxl) · ★1 · HTML — 基于 GenAI 的新高考日语自适应学习智能体
120. [wuxuanyou55-ai/OpenClaw-Gaokao-Chinese](https://github.com/wuxuanyou55-ai/OpenClaw-Gaokao-Chinese) · ★1 · — — 高考语文游戏化闯关系列，OpenClaw专用技能包
121. [xuanganx/career-navigator](https://github.com/xuanganx/career-navigator) · ★1 · Python — Career-to-major navigator skill for Chinese Gaokao students
122. [xupy6/moci](https://github.com/xupy6/moci) · ★1 · JavaScript — 墨词 Moci — 暖纸与陶土色的极简背单词 App：高考/四级/六级/考研/雅思 × 精选/全部 × 正序/乱序/频率，每个词都能问 AI。Android APK + PWA + 服务端 AI 代理。
123. [yaghandle/gaokao-geography-knowledge](https://github.com/yaghandle/gaokao-geography-knowledge) · ★1 · CSS — 高中地理知识库：课程体系、知识卡片与高考题库
124. [Yiding-HAN/essay-coach-report](https://github.com/Yiding-HAN/essay-coach-report) · ★1 · Python — AI 作文批改 + 升格报告生成器：上传作文扫描件，自动 OCR、按高考 60 分制评分、逐段【评】【改】红批注、思路导图与 850–1000 字升格文，一键导出 A4 横向 PDF。WorkBuddy Skill，也可作为独立脚本运行。
125. [yusheng266186-beep/beichen-codex](https://github.com/yusheng266186-beep/beichen-codex) · ★1 · HTML — 面向高中生的选科探索网页，提供夜航 / 领航两种谈心方式与星图报告。
126. [yuyiris/openclaw-skill--](https://github.com/yuyiris/openclaw-skill--) · ★1 · Python — 🎓 Gaokao-English-Helper: An OpenClaw skill tailored for Chinese high school seniors. 自动过滤无用字典释义，一键提取高考大纲词义、高频考试搭配及历年真题语境例句。AI…
127. [zaixiaxiaozhouya/gaokao-english-courseware](https://github.com/zaixiaxiaozhouya/gaokao-english-courseware) · ★1 · HTML — 把高考英语卷子变成单文件学生自学课件的 Agent Skill：阅读/七选五/完形/语法填空，含作答判分、四级提示、划词查词、中英对照、学习档案与打印
128. [ZBCs-StudioCr-CN/zhenti-scan-prototype](https://github.com/ZBCs-StudioCr-CN/zhenti-scan-prototype) · ★1 · JavaScript — 面向培训机构：以高中数学为核心（271 课标考点），向下溯源到 K12（初中/小学）先修盲区。提供学情诊断系统工具 + 续费证据链 + 教师话术体系 + 智能化续费运营 SOP，让机构续费从「靠嘴说」变成「靠数据」的系统解决方案
129. [zhouhengyi123/-xuetu](https://github.com/zhouhengyi123/-xuetu) · ★1 · JavaScript — AI 主动教，不是等你问 · 分步辅导 + 即时反馈 + 脚手架 · 支持中国大陆高考 / 日本共通テスト / 한국 수능
130. [zhuuujh/WJXSAT-Shanghai-Gaokao-Physics-Proposition-Assistant](https://github.com/zhuuujh/WJXSAT-Shanghai-Gaokao-Physics-Proposition-Assistant) · ★1 · Python — Enhanced based on the original physics proficiency test proposition skill set(WJXSAT_ShanghaiGaoKaoPhysicsExamSkill), this tool…
131. [18226200349/gaokao-ai](https://github.com/18226200349/gaokao-ai) · ★0 · TypeScript — gaokao-ai
132. [1985275027-oss/generative-ai-course-lab](https://github.com/1985275027-oss/generative-ai-course-lab) · ★0 · Python — 生成式人工智能课程实验 · 高考满分作文智能生成系统（FastAPI + OpenAI SDK + 提示词工程 + 满分范文库）
133. [1ccg/major-explorer](https://github.com/1ccg/major-explorer) · ★0 · — — AI-powered major & career exploration platform for Guangdong Gaokao studengts
134. [1LunarVeil/Tidelex](https://github.com/1LunarVeil/Tidelex) · ★0 · — — AI-powered low-cost local-first offline Windows English tool builds spelling/translation over recognition. AI handles grading…
135. [2621413329/ZZ-agent](https://github.com/2621413329/ZZ-agent) · ★0 · HTML — 高考政治知识库
136. [3221579498-alt/gaokao-ai](https://github.com/3221579498-alt/gaokao-ai) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
137. [3495445484-cpu/gaokao-ai-registration-website](https://github.com/3495445484-cpu/gaokao-ai-registration-website) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
138. [564988749615/chongqing-gaokao-history](https://github.com/564988749615/chongqing-gaokao-history) · ★0 · — — 重庆高考历史命题专家 - Claude Code 技能（Superpowers Skill）
139. [a83047666-glitch/inkstone-essay](https://github.com/a83047666-glitch/inkstone-essay) · ★0 · JavaScript — 砚台——基于生成式人工智能的高考作文智能训练与评测系统
140. [ai-magpie/magpie-xueka](https://github.com/ai-magpie/magpie-xueka) · ★0 · TypeScript — K12 学习、高考择校、大学官网、考研留学、学术搜索与论文写作，按场景整理的中文教育清单。
141. [aituli/gaokao-grader-teacher](https://github.com/aituli/gaokao-grader-teacher) · ★0 · — — 高考阅卷老师 Skill - 模拟真实高考阅卷场景，支持全科目智能评分
142. [AIzhiming123/gaokao-ai](https://github.com/AIzhiming123/gaokao-ai) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
143. [AllbestQ-Q/gaokao-essay-app](https://github.com/AllbestQ-Q/gaokao-essay-app) · ★0 · Python — AI 项目
144. [aloneusername/gaokao-volunteer-html-skill](https://github.com/aloneusername/gaokao-volunteer-html-skill) · ★0 · — — Codex skill for Chinese Gaokao volunteer application HTML reports
145. [bainobx/gaokao72](https://github.com/bainobx/gaokao72) · ★0 · HTML — make by DeepSeek
146. [baiyang-ai/gaokao_wish](https://github.com/baiyang-ai/gaokao_wish) · ★0 · — — 高考目标
147. [bcd4556/muse-gaokao-ai-tutor](https://github.com/bcd4556/muse-gaokao-ai-tutor) · ★0 · TypeScript — 高中错题AI视频讲解测试版
148. [benben951/gaokao-volunteer-ai-advisor](https://github.com/benben951/gaokao-volunteer-ai-advisor) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
149. [bennix/AIGaokao](https://github.com/bennix/AIGaokao) · ★0 · TypeScript — AIGaokao — 高考数学本地题库、知识图谱与 AI 智能出题桌面应用（支持 macOS / Windows / Linux）
150. [Benny-wcq/gaokao-reading-ai](https://github.com/Benny-wcq/gaokao-reading-ai) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
151. [blackholer-debug/gaokao-wiki](https://github.com/blackholer-debug/gaokao-wiki) · ★0 · TypeScript — 基于 LLM 的高考真题知识库平台，支持真题导入、智能解析、分类检索、AI 解题与打标。
152. [boyu0603-cyber/ai-opc-gaokao-assistant](https://github.com/boyu0603-cyber/ai-opc-gaokao-assistant) · ★0 · — — Portfolio case study for an AI-assisted Chinese Gaokao application planning system, focused on human-in-the-loop decision…
153. [buildforpeople4iv/life-restart-major](https://github.com/buildforpeople4iv/life-restart-major) · ★0 · — — 人生重开·选专业版 — 让高考生提前"活一遍"某专业毕业后人生的 AI 文字游戏 Skill
154. [Business-Unit-for-Gaokao/ai-gaokao-jobs-china](https://github.com/Business-Unit-for-Gaokao/ai-gaokao-jobs-china) · ★0 · Python — 高考专业AI工作替代率
155. [cattreemaybe/ai-wish-001-timetable](https://github.com/cattreemaybe/ai-wish-001-timetable) · ★0 · Python — AI-WISH-001 新高考智能走班排课工作台：OR-Tools CP-SAT、独立校验器、DSH 插件与 React 工作台
156. [cellgit/bearnext-plugins](https://github.com/cellgit/bearnext-plugins) · ★0 · JavaScript — 在 Claude、ChatGPT、Codex、Antigravity、T3 Code 里找英语听力、高考真题、考研真题
157. [Chahua0720/vertin-word-reader](https://github.com/Chahua0720/vertin-word-reader) · ★0 · JavaScript — 高考词库点读网页，包含维尔汀 GPT-SoVITS 本地音频和四选一闯关模式
158. [ChaseM900/lightread-ai-writing-coach](https://github.com/ChaseM900/lightread-ai-writing-coach) · ★0 · Python — Rubric-grounded English writing diagnosis (IELTS/TOEFL/Gaokao), deterministic validation gate, SQLite learner memory, SSE…
159. [chelsea0909/gaokao-ai](https://github.com/chelsea0909/gaokao-ai) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
160. [chelsea0909/gaokaoai-v2](https://github.com/chelsea0909/gaokaoai-v2) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
161. [CHEN-20220112/gaokao-agent](https://github.com/CHEN-20220112/gaokao-agent) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
162. [chen5677/gaokao-math-agent](https://github.com/chen5677/gaokao-math-agent) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
163. [chenyouhang2024-create/gaokao-chem-web](https://github.com/chenyouhang2024-create/gaokao-chem-web) · ★0 · HTML — 高考化学方程式语音默写：打开链接即可在浏览器里练习（无需安装）。
164. [cherishman2005/gaokao-agent](https://github.com/cherishman2005/gaokao-agent) · ★0 · — — 高考分析与总结
165. [codepa1o/skill-agent-lab](https://github.com/codepa1o/skill-agent-lab) · ★0 · Python — **基于 Skill 的高考/职业规划 Agent 测评系统**
166. [colorfulhouse/gaokao-ai](https://github.com/colorfulhouse/gaokao-ai) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
167. [columbalab/gaokao-ai-arena](https://github.com/columbalab/gaokao-ai-arena) · ★0 · Python — 高中理科大模型教育表现全自动横评基准与师生双盲评审台 (众从帮课题实验组)
168. [CsOH-Lawrence/esp32-s3-words](https://github.com/CsOH-Lawrence/esp32-s3-words) · ★0 · Python — ESP32-S3 Touch AMOLED vocabulary app: 3851-word Gaokao bank, 4 question types, SRS, Wi-Fi/DeepSeek/TTS
169. [curtaindoor/Postgraduate-Entrance-Examination-English-Composition-Navigation](https://github.com/curtaindoor/Postgraduate-Entrance-Examination-English-Composition-Navigation) · ★0 · — — 考研英语作文模板背诵与AI智能批改工具 | 小作文+大作文模板大全 | 历年真题带写 | 免费在线备考神器 专为考研英语作文备考设计的应用系统，帮助用户高效背诵作文模板句子，并提供AI智能批改功能。涵盖小作文、大作文分类练 习，例句背诵，历年真题范文带写…
170. [D2023091001000325/D2023091001000325.github.io](https://github.com/D2023091001000325/D2023091001000325.github.io) · ★0 · — — Hi I'm 丁凡钧（Dave)，5人小组relay-2027 的成员 ，AI大模型爱好者。相约2027：时间线的第一个落子海报原型为2027届高考生成人礼，原意"相约2027"。 于我，这不是高考之约，而是科研职业化之约：…
171. [dantewoo/gaokao-ai-advisor-skill](https://github.com/dantewoo/gaokao-ai-advisor-skill) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
172. [debulaorui/qingdao-exam-expert](https://github.com/debulaorui/qingdao-exam-expert) · ★0 · JavaScript — 青岛中高考错题诊断与辅导专家
173. [Demon0H/shiqing](https://github.com/Demon0H/shiqing) · ★0 · — — 高考古诗文易错字\虚词辨析学习应用 基于间隔重复算法的智能记忆训练
174. [dengrong011-ai/zhitian-gaokao](https://github.com/dengrong011-ai/zhitian-gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
175. [dev-longshun/gaokao-agent](https://github.com/dev-longshun/gaokao-agent) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
176. [dhhdhthbnfn/gaokao-essay-ai](https://github.com/dhhdhthbnfn/gaokao-essay-ai) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
177. [doctor-who-134/xuehai-site](https://github.com/doctor-who-134/xuehai-site) · ★0 · HTML — 学海 · 高考学习系统 3.0.0「墨潮」官网（静态站，无第三方脚本）
178. [DONZHOU-ctrl/bufu-ai-education](https://github.com/DONZHOU-ctrl/bufu-ai-education) · ★0 · Python — 大一期末作业，DSH做的，语文议论文方向，感觉只要高考还在AI工具做的再好也没辙（）为了易于展示只是让ai找了几个真实采访
179. [dr-190/Yunzai-gaokaocountdown-JS](https://github.com/dr-190/Yunzai-gaokaocountdown-JS) · ★0 · JavaScript — 高考（GaokaoCountdown）是一个适用于 TRSS-Yunzai 的高考倒计时插件，可查询距离高考的剩余时间，并附带励志语句。
180. [duanmeihua/Beijing-Gaokao-Math-AI](https://github.com/duanmeihua/Beijing-Gaokao-Math-AI) · ★0 · — — test respository for fun
181. [echo-lgtm/gaokao-volunteer-advisor](https://github.com/echo-lgtm/gaokao-volunteer-advisor) · ★0 · — — Codex skill for Chinese gaokao volunteer application planning
182. [EDSTimmy/shanghai-math-study](https://github.com/EDSTimmy/shanghai-math-study) · ★0 · TypeScript — 沪数研习 — 上海高考数学智能错题解析、学情诊断与科学组卷跨端工作台 (Tauri v2 + React + Rust)
183. [Eliott-lzh0610/english-vocabulary-skills](https://github.com/Eliott-lzh0610/english-vocabulary-skills) · ★0 · Python — A CET-4/6 English vocabulary pipeline for Claude Code. Extract word lists from official syllabus PDFs, filter CET-4 exclusive…
184. [ELSA-was/gaokao-classical-chinese](https://github.com/ELSA-was/gaokao-classical-chinese) · ★0 · HTML — 高考文言文实词1000句 - AI 学习数字产品
185. [eosshen/gaokao-ai-coach](https://github.com/eosshen/gaokao-ai-coach) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
186. [Eriscene/gaokao-agent-tutor](https://github.com/Eriscene/gaokao-agent-tutor) · ★0 · Python — Agent-built study loop for gaokao (Chinese college entrance exam). Students just chat - the agent does all the scaffolding.
187. [eroctchen/english-quiz](https://github.com/eroctchen/english-quiz) · ★0 · JavaScript — 英语刷题器 · 四六级 / 考研 / 高考 —— 纯前端单页离线真题刷题器（自动判分 / 错题本 / 查词 / 画笔批注 / AI 批改）。PolyForm Noncommercial 1.0.0：可自由使用与修改，禁止商业用途。
188. [Exmeaning/longyu-skill](https://github.com/Exmeaning/longyu-skill) · ★0 · — — 🐉 龙语 Skill (Longyu Skill) — 浓缩自《2026 高考外语（GPT 语）》，让任意大模型精准说出纯血当代 GPT / Codex 冷面龙语
189. [fankenan/AI-gaokao](https://github.com/fankenan/AI-gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
190. [Fiel-12/gk-essay](https://github.com/Fiel-12/gk-essay) · ★0 · Python — 高考满分作文智能应用
191. [flynn2121/gaokao-ai-recommend](https://github.com/flynn2121/gaokao-ai-recommend) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
192. [FrancisLv/ai-gaokao-counselor](https://github.com/FrancisLv/ai-gaokao-counselor) · ★0 · Go — （作者未填写描述；仓库名指向高考主题，主要语言：Go）
193. [freezetheflame/gaokao-math-ds](https://github.com/freezetheflame/gaokao-math-ds) · ★0 · — — 高考数学 LLM 数据集工程：构建高垂直领域数据用于小模型微调/后训练
194. [ft54482/lamplit-exam-review](https://github.com/ft54482/lamplit-exam-review) · ★0 · Python — 灯下看卷 (Lamplit Exam Review) — 先看见你做对的那一步，再一起走下一步。中国高中九科试卷深度会诊、盲审复核与 15 分钟复测开源 Agent Skill
195. [furinaxza/gaokao-reader](https://github.com/furinaxza/gaokao-reader) · ★0 · TypeScript — AI-powered English reading practice app with DeepSeek, vocabulary highlighting, and TTS narration
196. [gdshjzm/Gaokao-LLM-data](https://github.com/gdshjzm/Gaokao-LLM-data) · ★0 · Python — an LLM answer to Gaokao Dataset
197. [gitarkdu/xiaoshutong](https://github.com/gitarkdu/xiaoshutong) · ★0 · Python — AI驱动的智能高考学习伴侣
198. [halfoffive/gaokao-essay-revision-skill](https://github.com/halfoffive/gaokao-essay-revision-skill) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
199. [HamlitonAlex/hubei-skill-gaokao](https://github.com/HamlitonAlex/hubei-skill-gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
200. [hanhan0906-del/gaokao-major-requirements-review](https://github.com/hanhan0906-del/gaokao-major-requirements-review) · ★0 · Python — AI 辅助、来源驱动的 883 个本科专业“学科要求”审校流程
201. [hellowinter2025/ai-essay-grading-experiment](https://github.com/hellowinter2025/ai-essay-grading-experiment) · ★0 · HTML — AI essay grading experiment results and analysis
202. [hezhi3f/ai-gaokao](https://github.com/hezhi3f/ai-gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
203. [hongyuw007-cloud/gaokao-essay-app](https://github.com/hongyuw007-cloud/gaokao-essay-app) · ★0 · Python — 高考满分作文智能应用：多用户 AI 作文生成与作品管理
204. [huanghao-rex/wenfenskill](https://github.com/huanghao-rex/wenfenskill) · ★0 · Python — wenfenskill: 九科中学生与高考错因诊断、补学迁移与复习排序 Skill（纯 Markdown 候选包）
205. [IcyBlue17/NUEAGUC-Countdown](https://github.com/IcyBlue17/NUEAGUC-Countdown) · ★0 · HTML — 高考倒计时网页，Coded By AI
206. [iefnaf/mcp-gaokao](https://github.com/iefnaf/mcp-gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
207. [imyyz1128/gaokao-studio](https://github.com/imyyz1128/gaokao-studio) · ★0 · Python — 高考作文智能写作系统
208. [iuiang/codex-high-school-essay-review](https://github.com/iuiang/codex-high-school-essay-review) · ★0 · Python — A Codex skill for grading Chinese high-school exam essays with a four-band rubric, revision suggestions, rewritten essays and…
209. [jiezishu000/xingtu-nav](https://github.com/jiezishu000/xingtu-nav) · ★0 · TypeScript — 高考 AI 导航站
210. [Jiuxiao-yunwai/derivative-point-picking](https://github.com/Jiuxiao-yunwai/derivative-point-picking) · ★0 · — — 导数取点.skill：让 AI 用高考阅卷友好的方式证明导数题
211. [jiyiweigu/zhixuan](https://github.com/jiyiweigu/zhixuan) · ★0 · Python — Zhixuan - AI assistant for Chinese college application (Gaokao) based on RAG knowledge base. Entry for the 2026 National…
212. [jychan666/english-speak-tutor](https://github.com/jychan666/english-speak-tutor) · ★0 · Vue — 广东高考英语听说考试提分平台 - CELST Speaking Tutor
213. [KaiInssy/Gaokaoapp](https://github.com/KaiInssy/Gaokaoapp) · ★0 · — — 一个简单的高考辅导辅助软件
214. [karlzhu07/beijing-gaokao-english-essay-reviser](https://github.com/karlzhu07/beijing-gaokao-english-essay-reviser) · ★0 · — — A Codex skill for precise Beijing Gaokao English essay revision while preserving the student's original meaning.
215. [kneenewbee-cell/gaokao-agent](https://github.com/kneenewbee-cell/gaokao-agent) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
216. [l-encre/essay-coach](https://github.com/l-encre/essay-coach) · ★0 · Python — 一个面向高考议论文的 AI 写作教练。
217. [l2079436305-lang/tutor-assistant](https://github.com/l2079436305-lang/tutor-assistant) · ★0 · — — 一对一理科家教备课助手 — Claude Code Skill。两种教学模式：体系重建+诊断训练。陕西中高考风格。
218. [LanXiYaa/gsedu-auto-upload](https://github.com/LanXiYaa/gsedu-auto-upload) · ★0 · Python — 甘肃省综合素质评价系统辅助上传工具：Tkinter 图形界面 + Playwright 自动抓参 + AI 智能分析 + 内置提交配置
219. [laosu6666/GKRsysterm](https://github.com/laosu6666/GKRsysterm) · ★0 · — — This is a systerm driven by AI for Gaokao preference submission.
220. [lch2118163539-prog/shanghai-gaokao-converter](https://github.com/lch2118163539-prog/shanghai-gaokao-converter) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
221. [Leo601836/K12](https://github.com/Leo601836/K12) · ★0 · JavaScript — AI education platform for Chinese K–12 learning, focused on senior high school and Gaokao.
222. [lichengcan/gaokao-rag-backend](https://github.com/lichengcan/gaokao-rag-backend) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
223. [lichengcan/gaokao-rag-frontend](https://github.com/lichengcan/gaokao-rag-frontend) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
224. [lihao-24/gaokao-ai](https://github.com/lihao-24/gaokao-ai) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
225. [like202666666-art/sichuan-gaokao-2026-refs](https://github.com/like202666666-art/sichuan-gaokao-2026-refs) · ★0 · — — Reference images for Sichuan Gaokao 2026 AI short generation
226. [LikeThWind/spring-ai-gaokao](https://github.com/LikeThWind/spring-ai-gaokao) · ★0 · — — 高考智能问答
227. [lily-880/xuxie](https://github.com/lily-880/xuxie) · ★0 · Python — GPT-2 量级模型上的高考英语读后续写：SFT 与 on-policy DPO，留出 80 题，模拟题干净率 71%。
228. [lin-AILab/3d-exam-explanation-web](https://github.com/lin-AILab/3d-exam-explanation-web) · ★0 · JavaScript — 格物课堂 · 五年真题互动精讲｜点击下方链接在线体验广东高考物理，跟随板书和语音讲解做 76 个互动实验。跨平台 Skill 技能包和完全离线版 HTML 可在 README 顶部直接下载。
229. [linkininke/gaokao-beikao](https://github.com/linkininke/gaokao-beikao) · ★0 · TypeScript — Shanxi gaokao prep console + Anki AI/CS deck pipeline
230. [linmoIO/llm_vs_gaokao](https://github.com/linmoIO/llm_vs_gaokao) · ★0 · — — 赛博斗蛐蛐；各大模型battle高考数学卷压轴题
231. [LittleMoreInteresting/gaokao-agent](https://github.com/LittleMoreInteresting/gaokao-agent) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
232. [liu-111-yuan/-gaokao-essay-agent](https://github.com/liu-111-yuan/-gaokao-essay-agent) · ★0 · Python — 高考作文生成
233. [liu-111-yuan/gaokao-essay-agent](https://github.com/liu-111-yuan/gaokao-essay-agent) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
234. [liu-111-yuan/gaokao-essay-ai](https://github.com/liu-111-yuan/gaokao-essay-ai) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
235. [liubaijun777-ship-it/gaokao-english-teaching-design-skill](https://github.com/liubaijun777-ship-it/gaokao-english-teaching-design-skill) · ★0 · — — Claude Code skill for high school English lesson design, distilled from 33 research articles by Tang Bangshun (唐邦顺)
236. [liuxusummer/gaokao-advisor](https://github.com/liuxusummer/gaokao-advisor) · ★0 · TypeScript — Smart college application advisor for Chinese high school students, powered by data and AI.
237. [liwei123o0/ai-video-creator](https://github.com/liwei123o0/ai-video-creator) · ★0 · Python — AI短剧创作 — 逆向高考
238. [lixingyun390-rgb/ai-gaokao-life-strategist-Description-AI-Visibility-Private](https://github.com/lixingyun390-rgb/ai-gaokao-life-strategist-Description-AI-Visibility-Private) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
239. [location0/lihua-writing-coach](https://github.com/location0/lihua-writing-coach) · ★0 · — — 高考英语作文AI练习助手 | Gaokao English Writing Coach
240. [Lucas67stark/stem-exam-study-packs](https://github.com/Lucas67stark/stem-exam-study-packs) · ★0 · HTML — 免费数理化硬核备考急救包（大学物理期末10大模型 + 高三高考理数化6大压轴模型）：A4打印讲义、Anki原子化卡包、Obsidian双链笔记与免登录交互微实验
241. [luohanyuan-123/ai-essay-generator](https://github.com/luohanyuan-123/ai-essay-generator) · ★0 · Python — 生成式AI实验：高考满分作文智能应用
242. [lxztry/nanjing-zhongkao](https://github.com/lxztry/nanjing-zhongkao) · ★0 · HTML — 南京中考冲刺备考平台 - 历年真题、错题本、AI智能辅导，助力考生高效复习
243. [lyx0307/ai-consultant](https://github.com/lyx0307/ai-consultant) · ★0 · HTML — 一款基于 LangChain4j+通义千问大模型应用开发，使用阿里云百炼大模型平台调用API：文本生成模型千问-max，文本向量模型通用文本向量-v4的应用，面向高考学子提供大学情况查询。/An application developed based…
244. [lzclzclzclzclzclzc/English-Essay-Scoring-Platform](https://github.com/lzclzclzclzclzclzc/English-Essay-Scoring-Platform) · ★0 · TypeScript — AI scoring platform for gaokao English essay
245. [lzm624228/AI-Save-My-Gaokao](https://github.com/lzm624228/AI-Save-My-Gaokao) · ★0 · — — AI驱动的高考自救社会实验
246. [lzm624228/AI-Save-My-Gaokao1](https://github.com/lzm624228/AI-Save-My-Gaokao1) · ★0 · — — AI驱动的高考自救社会实验
247. [Lzy20021010/lzygaokaohelper-v2](https://github.com/Lzy20021010/lzygaokaohelper-v2) · ★0 · Python — 基于Django+LangGraph的高招咨询数字化工作平台后端，提供RAG智能检索、Agent方案生成与考生档案管理API。
248. [Maoshuyong/gaokao-agent](https://github.com/Maoshuyong/gaokao-agent) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
249. [mattochxueii/henan-gaokao-database](https://github.com/mattochxueii/henan-gaokao-database) · ★0 · Python — Agent Skill, deterministic Python QA gates & cross-model blind-review harness for 8,571 Chinese Gaokao exam questions — Grok…
250. [meetqy/dai-shi](https://github.com/meetqy/dai-shi) · ★0 · TypeScript — 成都戴氏教育高考中心总部官方网站
251. [melvinbrooklyn640021-dev/-RAG](https://github.com/melvinbrooklyn640021-dev/-RAG) · ★0 · — — 用于回答语文高考真题
252. [mgaucmd-cmyk/science_agent](https://github.com/mgaucmd-cmyk/science_agent) · ★0 · Python — 本物理智能体面向中小学及大学全学段师生，立足核心考点，打造严谨且趣味的物理科普与答疑体系。核心功能与特色如下： 精准剖析与考情适配：深挖底层物理原理与解题逻辑，严格贴合中考、高考及大学各学段考情需求。…
253. [michaelhuo2030/pbl-gaokao-system](https://github.com/michaelhuo2030/pbl-gaokao-system) · ★0 · — — PBL (Project-Based Learning) framework for ages 2-18, aligned with China's 高考 exam system, built for the AI era. Transforms…
254. [midmayazz-cell/vocab-app-gaokao](https://github.com/midmayazz-cell/vocab-app-gaokao) · ★0 · HTML — 智能背单词 - 高考词汇记忆曲线学习
255. [MikoYeah/WePaper](https://github.com/MikoYeah/WePaper) · ★0 · HTML — 印刷级中高考组卷排卷、配套机读答题卡、批量 OMR 扫卡网阅与在线考试一体化平台（Go 单二进制 + Typst + KaTeX）
256. [mio-aotearoa/AIinNCEE](https://github.com/mio-aotearoa/AIinNCEE) · ★0 · Shell — AI in NCEE (gaokao,高考) moved to
257. [moiLaird/Gaokao-Math-LLM](https://github.com/moiLaird/Gaokao-Math-LLM) · ★0 · Python — LLM evaluation on 2026 Gaokao math problems.
258. [mountainsclimb/study-platform](https://github.com/mountainsclimb/study-platform) · ★0 · Python — 知序学习平台：高考题库练习 + 错题复习 + 拍题入库 + 学情洞察 + 课堂/工坊（FastAPI + 原生 JS）
259. [MrZhaoZQ/gaokao](https://github.com/MrZhaoZQ/gaokao) · ★0 · Vue — An AI tool mini program for filling out college entrance examination preferences
260. [muke1838-cloud/gaokao-major-advisor](https://github.com/muke1838-cloud/gaokao-major-advisor) · ★0 · HTML — Gaokao major advisor skill for evaluating majors, job routes, employer tiers, salary samples, and four-year career outlooks.
261. [Mwg806/AI_Education](https://github.com/Mwg806/AI_Education) · ★0 · Python — 问鹿 AI Education：面向新高考全国Ⅰ卷的多智能体教与学平台，覆盖个性化规划、题库与 AI 混合诊断、作业辅导、外语训练、教师智能备课与专业知识图谱，并提供短信免密登录和管理员治理。
262. [MWZcool/exam-answer-cards](https://github.com/MWZcool/exam-answer-cards) · ★0 · — — 高考风格解题答案卡与物理动画工作流（DSH Agent Skill）
263. [NailFec/RubricFlow](https://github.com/NailFec/RubricFlow) · ★0 · TypeScript — This web-based application enables teachers to use AI to grade students' English open-ended responses—such as translations…
264. [newchickenbee/gaokao-ai-agent](https://github.com/newchickenbee/gaokao-ai-agent) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
265. [nhy888nzqk/shengxue-live](https://github.com/nhy888nzqk/shengxue-live) · ★0 · — — 框框看升学 · 高考升学直播知识库
266. [NorthernDream-Dirge/College-Entrance-Exam-Intelligent-Consultation-Assistant](https://github.com/NorthernDream-Dirge/College-Entrance-Exam-Intelligent-Consultation-Assistant) · ★0 · Python — 高考智能咨询助手（本项目只是一个练手作业）
267. [oliver19880910/claude-math-videos](https://github.com/oliver19880910/claude-math-videos) · ★0 · HTML — Claude 做的数学视频：黎曼猜想科普 + 2025 高考全国一卷第 19 题讲解
268. [oliver19880910/fujian-gaokao-math](https://github.com/oliver19880910/fujian-gaokao-math) · ★0 · HTML — 福建高考数学真题 · 大题逐题讲解（2010–2026 理科，88 道题全配视频），由 Claude 制作
269. [OliverCaroo/sh-exam-daily-showcase](https://github.com/OliverCaroo/sh-exam-daily-showcase) · ★0 · CSS — 上海中高考政策日报 Agent 的公开安全演示
270. [orangerkt/GAOKAO-AGENT](https://github.com/orangerkt/GAOKAO-AGENT) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
271. [otis-go/gaokao_multi-agents-main](https://github.com/otis-go/gaokao_multi-agents-main) · ★0 · Python — Multi-agent system for Gaokao-oriented workflows
272. [Pa345-ai/Gaokao-engine](https://github.com/Pa345-ai/Gaokao-engine) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
273. [PA733/Mirai-GaoKaoBot](https://github.com/PA733/Mirai-GaoKaoBot) · ★0 · C++ — （作者未填写描述；仓库名指向高考主题，主要语言：C++）
274. [pellx/gaokao-knowledge-network](https://github.com/pellx/gaokao-knowledge-network) · ★0 · JavaScript — Personal Gaokao knowledge network API and MCP service
275. [Polaris-Wo/NovelReader](https://github.com/Polaris-Wo/NovelReader) · ★0 · JavaScript — 看小说学英语的 Windows 桌面阅读器：把中文小说按考纲难度（高考/四级/六级/考研/雅思/托福）翻译成英文精读，支持点词查词、英英释义、AI 语境解读、生词本与学习统计，并可搜索维基文库 / Project Gutenberg 公版书库…
276. [qianrulin666/dsh-games](https://github.com/qianrulin666/dsh-games) · ★0 · HTML — 植物大战僵尸：做题版 — 在线试玩（AI 学习实验室 + 750 分高考评分）
277. [qianw9907-glitch/gaokao-college-application-skill](https://github.com/qianw9907-glitch/gaokao-college-application-skill) · ★0 · Python — A Codex skill for Gaokao college application planning and official-data verification. For reference only; always verify with…
278. [qjianxun750-stack/gaokao-ai-tool](https://github.com/qjianxun750-stack/gaokao-ai-tool) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
279. [qwz102030/gaokao-essay-app](https://github.com/qwz102030/gaokao-essay-app) · ★0 · Python — 高考满分作文智能应用：FastAPI + OpenAI SDK + 提示词工程（实验1）
280. [QZDH-Your-AI-study-assistant/CogniEnsemble-GaokaoXIAOTI-1](https://github.com/QZDH-Your-AI-study-assistant/CogniEnsemble-GaokaoXIAOTI-1) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
281. [RandolphVI/AI_GaoKao](https://github.com/RandolphVI/AI_GaoKao) · ★0 · Python — AI bench for GaoKao datasets.
282. [Ripple-Chance/MyWord](https://github.com/Ripple-Chance/MyWord) · ★0 · Python — AI Vocabulary Notebook Agent serves Gaokao & postgraduate English learners. Upload English images or text, it extracts new…
283. [roji888/zhixu-guangdong-it-xuekao](https://github.com/roji888/zhixu-guangdong-it-xuekao) · ★0 · JavaScript — 广东高中信息技术学考题库：历年真题、专项刷题、全真模考、自动评分与组卷导出。
284. [Rundll64/AnswerSheetScanner](https://github.com/Rundll64/AnswerSheetScanner) · ★0 · Kotlin — 智能答题卡扫描阅卷系统 - 纯本地离线 OMR 识别、中高考考务红盲光学滤波、自适应四角对齐校正、在线成绩统计与 A4 Word/PDF 答题卡生成器
285. [SaharaAnt/gaokao-agent](https://github.com/SaharaAnt/gaokao-agent) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
286. [saltyfish88/Shanghai-Gaokao](https://github.com/saltyfish88/Shanghai-Gaokao) · ★0 · — — 我高中时的高考资料残留
287. [SapphireStone77/gaokao-english-coach](https://github.com/SapphireStone77/gaokao-english-coach) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
288. [SavageNoah/tabbit-gaokao-decision-desk-agent](https://github.com/SavageNoah/tabbit-gaokao-decision-desk-agent) · ★0 · — — Tabbit Agent: family decision desk for Gaokao university application planning.
289. [shengdabai/Dev-Guides-Collection](https://github.com/shengdabai/Dev-Guides-Collection) · ★0 · — — Practical, copy-paste-ready bilingual (中文/EN) guides for Cursor, Claude Code, Antigravity & AI-assisted Gaokao prep.
290. [shengdabai/Gaokao-Review](https://github.com/shengdabai/Gaokao-Review) · ★0 · TypeScript — AI 高考智能复习助手:苏格拉底式 AI 导师 + 历年真题考点分析 + 拍照解题,网页与安卓双端。React + TypeScript + Gemini + Vercel。
291. [shengdabai/Trae-Projects](https://github.com/shengdabai/Trae-Projects) · ★0 · Python — AI + Chinese-teaching tools built in public with Trae: gaokao AI tutor, EN↔ZH learning app, and DIY Claude-style CLI agents.
292. [shoushou100/ruyi-study-buddy](https://github.com/shoushou100/ruyi-study-buddy) · ★0 · Python — 🎓 如意学伴 — 北京高考智能学习助手
293. [sissc0731/passive-income-toolkit](https://github.com/sissc0731/passive-income-toolkit) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
294. [Soilder-revlotion/Gaokao-Volunteer-AI-Assistant](https://github.com/Soilder-revlotion/Gaokao-Volunteer-AI-Assistant) · ★0 · HTML — help gaokaoer
295. [SomeVincentZyuMaths/gpt-make-2026_national_1_q10_dihedral_tracks](https://github.com/SomeVincentZyuMaths/gpt-make-2026_national_1_q10_dihedral_tracks) · ★0 · TypeScript — 📐 2026 高考全国Ⅰ卷第 10 题：Three.js 三维互动演示与 Remotion 动画，附 1080p60 真人原声讲解 🎬
296. [Soulshop/gaokao-coach-package](https://github.com/Soulshop/gaokao-coach-package) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
297. [sterdusts/Weiming-Heart](https://github.com/sterdusts/Weiming-Heart) · ★0 · JavaScript — AI-powered life direction exploration mini program for post-Gaokao students. | 面向高考后学生的 AI 访谈式人生方向探索小程序原型。
298. [SunIsAlex/gaozhong-tiku](https://github.com/SunIsAlex/gaozhong-tiku) · ★0 · TypeScript — Open-source Chinese High School Question Bank (物化生语数英) — 44,084 papers, 29,590 LaTeX questions, 20,706 figures, 2D PDF-to-LaTeX…
299. [supreming7-del/gaokao-ai](https://github.com/supreming7-del/gaokao-ai) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
300. [surajpandey111/ai](https://github.com/surajpandey111/ai) · ★0 · — — ts our Web app,Its Leverage the features of Text understanding like Human and Give Result specific to that as well as Super…
301. [surajpandey111/AI-For-Every-Day-Work](https://github.com/surajpandey111/AI-For-Every-Day-Work) · ★0 · — — ts our Web app,Its Leverage the features of Text understanding like Human and Give Result specific to that as well as Super…
302. [Tang34re3/cursor-skill-wenyan-shici-corpus](https://github.com/Tang34re3/cursor-skill-wenyan-shici-corpus) · ★0 · — — Helps to buid a shi-ci corpus based on Gaokao
303. [TeacupDev-2006/yanzheng](https://github.com/TeacupDev-2006/yanzheng) · ★0 · Python — 研证 · 毕业论文评卷团 Agent — 模拟高考评卷机制（多团独立打分/分差仲裁/作假一票否决）的本科毕业论文质量审查系统 | Thesis review panel agent (DeepSeek multi-agent)
304. [Theater-ahyeon/-KnowledgeStage-](https://github.com/Theater-ahyeon/-KnowledgeStage-) · ★0 · JavaScript — 本项目旨在为高中生和大学生提供一个高效的自学平台，帮助他们在没有传统课堂环境的情况下自主学习并提高学术水平。平台通过整合优质的学习资源、智能推荐、自动答疑、互动交流等功能，支持学生在备考高考、提升学科能力的过程中取得优异成绩。同时…
305. [Thioacetone/chem-question-agent](https://github.com/Thioacetone/chem-question-agent) · ★0 · JavaScript — AI-powered chemistry exam question generator for Chinese Gaokao
306. [tirelessone/gaokao-volunteer-skill](https://github.com/tirelessone/gaokao-volunteer-skill) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
307. [tizzyT1/gaokao-agent](https://github.com/tizzyT1/gaokao-agent) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
308. [U-seon/gaokao-essay-ai](https://github.com/U-seon/gaokao-essay-ai) · ★0 · Python — 高考满分作文智能生成应用 —— 基于 FastAPI、OpenAI SDK 与提示工程的生成式AI课程实验
309. [uckkk/dsh-gaokao-split](https://github.com/uckkk/dsh-gaokao-split) · ★0 · JavaScript — 备考时间拆解
310. [umr-z1/toy-agent](https://github.com/umr-z1/toy-agent) · ★0 · — — 趣味 AI Agent 合集 — 棋牌游戏/高考/愚人节/旅行/面试学习等各类玩具级 Agent 项目
311. [Viver12138/Chilon](https://github.com/Viver12138/Chilon) · ★0 · Python — An AI-powered teaching assistant for high school mathematics, combining a structured knowledge base of textbooks, Gaokao…
312. [Voricphy/Question-Paper-Generator](https://github.com/Voricphy/Question-Paper-Generator) · ★0 · Python — Gaokao English paper generation with RAG, LangGraph, Gradio and FastAPI
313. [wangyingxuan383-ai/astrbot_plugin_gaokao_sim](https://github.com/wangyingxuan383-ai/astrbot_plugin_gaokao_sim) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
314. [wangzhaoxu392-boop/gaokao-math-paper-builder](https://github.com/wangzhaoxu392-boop/gaokao-math-paper-builder) · ★0 · Python — 高考数学分层题库、题答配对、自动质检与 Word/PDF 组卷系统
315. [waveboxer/gaokao-study](https://github.com/waveboxer/gaokao-study) · ★0 · JavaScript — 高中理科自学助手 v1.4.0 - 人教版生物/物理、实验模拟、题库、PDF/Excel 导出、AI 答疑、Android APK
316. [wayland123456/english-writing-grader](https://github.com/wayland123456/english-writing-grader) · ★0 · JavaScript — 高考英语应用文智能批改平台｜15分制五档细则·要点覆盖·语言诊断·A4报告导出（纯静态，零后端）
317. [whofly2016/gaokao-visual-lab](https://github.com/whofly2016/gaokao-visual-lab) · ★0 · HTML — 高考核心概念交互式可视化 demo(导数/抛体运动3D/向量投影)— 单文件零依赖,仅自绘抽象模型
318. [whygugesooslim/physics-question-bank](https://github.com/whygugesooslim/physics-question-bank) · ★0 · Python — 高中物理本地题库与组卷系统｜按教学进度、考点和难度筛选，题族去重、离线检索与学生/答案双版导出
319. [WoF44/gaokao-essay-ai](https://github.com/WoF44/gaokao-essay-ai) · ★0 · Python — 高考作文智能生成应用
320. [woxiao498/cs-math-skill-tree](https://github.com/woxiao498/cs-math-skill-tree) · ★0 · JavaScript — 广东省 3+证书（高职高考）数学技能树：11 个领域 / 108 个技能 / 296 条知识点，按往年卷面分值定重要度，前置解锁，纯静态离线可用。
321. [wuxuanyou55-ai/OpenClaw-Gaokao-English](https://github.com/wuxuanyou55-ai/OpenClaw-Gaokao-English) · ★0 · — — 高考英语80小时极速通关系统，融合自然习得与重逆向融通。
322. [wwwidk1234/english-writing-corpus](https://github.com/wwwidk1234/english-writing-corpus) · ★0 · Python — 高考英语作文语料库小工具，使用 deepseek vibe coding 花费 1 元做成
323. [wwwwzhuangkai-glitch/GaoKaoTingLi](https://github.com/wwwwzhuangkai-glitch/GaoKaoTingLi) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
324. [wzekin/gaokao-tutor](https://github.com/wzekin/gaokao-tutor) · ★0 · Go — 帮小旺姐姐做的高考辅导报名后台
325. [wzekin/gaokao-tutor-behind](https://github.com/wzekin/gaokao-tutor-behind) · ★0 · Vue — 高考报名后端查看系统
326. [wzekin/Gaokao-tutor-webapp](https://github.com/wzekin/Gaokao-tutor-webapp) · ★0 · JavaScript — 帮小旺姐姐做的平台前端
327. [Xeno4396/gaokao-pathfinder-agent](https://github.com/Xeno4396/gaokao-pathfinder-agent) · ★0 · HTML — Explainable AI agent for Inner Mongolia Gaokao school and major recommendations
328. [xiaopi668/dsh-skill-exam-paper-builder](https://github.com/xiaopi668/dsh-skill-exam-paper-builder) · ★0 · Python — DSH skill: one command turns a JSON spec into a gaokao-style exam paper, answer sheet and answer key (DOCX/PDF)
329. [xiaoxiong-glitch/gaokao-essay-app](https://github.com/xiaoxiong-glitch/gaokao-essay-app) · ★0 · Python — 高考满分作文智能应用 - 基于 FastAPI + DeepSeek 大模型 + 提示工程（生成式人工智能课程实验一）
330. [xin627720-dotcom/gaokao-vocab-claude](https://github.com/xin627720-dotcom/gaokao-vocab-claude) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
331. [Xu-0402/gaokao-essay-ai](https://github.com/Xu-0402/gaokao-essay-ai) · ★0 · Python — 高考满分作文智能应用
332. [xuyuchen231-stack/HighSchool-English-Forge](https://github.com/xuyuchen231-stack/HighSchool-English-Forge) · ★0 · Python — A comprehensive AI-powered high school English teaching and Gaokao exam analysis skill, featuring evidence-annotated reading…
333. [xuyuchen231-stack/HighSchool-Math-Forge](https://github.com/xuyuchen231-stack/HighSchool-Math-Forge) · ★0 · Python — AI-powered high school mathematics teaching and Gaokao exam-solving skill with LaTeX, Python scientific visualization, symbolic…
334. [xx205/New_Curriculum_Standard_1_Math](https://github.com/xx205/New_Curriculum_Standard_1_Math) · ★0 · — — AI solution for solving problems from China’s Gaokao New Curriculum Standard 1
335. [yangxiaoya111/gaokao-essay-ai](https://github.com/yangxiaoya111/gaokao-essay-ai) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
336. [yaoyao1221-svg/-ai](https://github.com/yaoyao1221-svg/-ai) · ★0 · HTML — 详细了解新高考新课标政策下各学段学校和教师面临的现实压力，ai能够具体帮助学校老师用户做什么体现什么价值
337. [YearnYan/gaokao-paper-factory](https://github.com/YearnYan/gaokao-paper-factory) · ★0 · HTML — AI?????? - ??????????
338. [yhny1001/gaokao-advisor-skills](https://github.com/yhny1001/gaokao-advisor-skills) · ★0 · — — Gaokao advisor skill
339. [yinkai-dev/zhejiang-physics-bank](https://github.com/yinkai-dev/zhejiang-physics-bank) · ★0 · JavaScript — yinkai 的浙江高考物理题库：按备考年份、首考/二考、试卷和主题检索的静态题库。
340. [yinkai-dev/zhejiang-physics-kg](https://github.com/yinkai-dev/zhejiang-physics-kg) · ★0 · JavaScript — 浙江高考物理 Agent-Native 六维正交知识图谱（592受控节点 / 1355条有向边 / 零超纲推理与盲测验真）
341. [yizhou1313/fengtai-gaokao-agent](https://github.com/yizhou1313/fengtai-gaokao-agent) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
342. [yjin5562-dev/youguihua-gaokao-volunteer-planning-skill](https://github.com/yjin5562-dev/youguihua-gaokao-volunteer-planning-skill) · ★0 · Python — AI agent skill for Gaokao volunteer application planning with Youguihua rank-first workflow
343. [yusheng266186-beep/beichen](https://github.com/yusheng266186-beep/beichen) · ★0 · HTML — 面向高中生的 AI 选科陪伴网页，通过谈心整理学科体验、兴趣与组合参考。
344. [yusheng266186-beep/self-manual](https://github.com/yusheng266186-beep/self-manual) · ★0 · HTML — 从真实经历、热爱和情境对话出发，帮助高中生整理核心驱动与专业探索方向。
345. [yutongzhao2008-outlook/BeijingGaokao2027](https://github.com/yutongzhao2008-outlook/BeijingGaokao2027) · ★0 · HTML — AI辅导
346. [yx12682-stack/gaokao-ai-recommender](https://github.com/yx12682-stack/gaokao-ai-recommender) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
347. [yy6i/gaokao-essay-app](https://github.com/yy6i/gaokao-essay-app) · ★0 · Python — 高考作文智能应用：基于 FastAPI、React 和提示工程的生成式人工智能课程实验
348. [yy6i/WenQiAI](https://github.com/yy6i/WenQiAI) · ★0 · Python — 基于DeepSeek与FastAPI的高考作文智能创作与评价平台
349. [yyh-0428/smart-exam-generator](https://github.com/yyh-0428/smart-exam-generator) · ★0 · HTML — AI 驱动的智能高考模拟考试系统
350. [Z0cc/3Plus-study](https://github.com/Z0cc/3Plus-study) · ★0 · HTML — 广东3+证书高职高考数学、英语、语文速查知识库
351. [z324169276/hubei-cs-exam-coach](https://github.com/z324169276/hubei-cs-exam-coach) · ★0 · JavaScript — 湖北技能高考计算机类 · 师生错题工作台：AI 试卷录入、按知识点出卷、在线答题、错题统计与操作题批改
352. [z324169276/hubei-exam-skills](https://github.com/z324169276/hubei-exam-skills) · ★0 · — — 湖北技能高考计算机类 Agent Skills：按考纲出题、整卷组卷、判分与错因分析
353. [z3Ra1n/nanti-dongqilai](https://github.com/z3Ra1n/nanti-dongqilai) · ★0 · TypeScript — 难题动起来：AI 把高考物理压轴题建模成 JSON，本地引擎独立模拟、核对答案，按小问播放动画
354. [Zbk1214/AI-Gaokao-App](https://github.com/Zbk1214/AI-Gaokao-App) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
355. [ZHANGQINGKANG/gaokao-essay-ai](https://github.com/ZHANGQINGKANG/gaokao-essay-ai) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
356. [zhangwenbogit/gaokao-agent](https://github.com/zhangwenbogit/gaokao-agent) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
357. [zhaolianpeng/gaokao-ai](https://github.com/zhaolianpeng/gaokao-ai) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
358. [zhouha9292-create/xiaomai-hubei-exam](https://github.com/zhouha9292-create/xiaomai-hubei-exam) · ★0 · HTML — 小麦课堂 - 湖北成人高考学校专业查询网站
359. [ZHUOLIN0928/math-graphics](https://github.com/ZHUOLIN0928/math-graphics) · ★0 · Python — 中国高中数理高考试卷标准矢量题图与立体几何绘制引擎 (Pure Python stdlib + AppKit 300+ DPI + CLI + MCP Server)
360. [Zihang-He/gaokao_ai](https://github.com/Zihang-He/gaokao_ai) · ★0 · TypeScript — This is a small agent that helps you decide on the right direction
361. [zjl-2006/gaokao-essay-ai](https://github.com/zjl-2006/gaokao-essay-ai) · ★0 · Python — 课程实验一：高考满分作文智能应用
362. [zm378/-](https://github.com/zm378/-) · ★0 · — — 学习助手」是高中理科（物化地）自学的随身工具，添加到 iPhone 主屏即成一个应用：全屏、断网可用。六个模块——公式速查：82 条数理化公式与二级结论，21 条配图，可拍题识别匹配；背单词：4163 个高考词，732 个真题高频优先，按…
363. [zoujinglong666/gaokao-agent](https://github.com/zoujinglong666/gaokao-agent) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
364. [zuozhu11/record-my-learning-state-of-CS-and-AI](https://github.com/zuozhu11/record-my-learning-state-of-CS-and-AI) · ★0 · — — After gaokao, I start my journey of learning CS and AI. I want to record my learning stage and find someone that have same…
365. [zy-Mason/Gaokao-English-Helper](https://github.com/zy-Mason/Gaokao-English-Helper) · ★0 · Python — 面向高考英语备考教学。解决词汇挑选问题，提高词汇掌握能力，批量获得高质量默写纸。
366. [Zz1206Zz/zeng-tutor](https://github.com/Zz1206Zz/zeng-tutor) · ★0 · HTML — 曾学长家教个人简历网站 - 高考608分，英语137分，小初高数学物理英语辅导
367. [zzz1465720680/gaokao-ai-learning-system](https://github.com/zzz1465720680/gaokao-ai-learning-system) · ★0 · JavaScript — 面向 2027 福建新高考的本地化六科 AI 备考系统与语文双轨工作台（公开脱敏版）

## 4. 爬虫 / 数据采集 / 公开数据集

1. [leishufei/JS-Crack-Records](https://github.com/leishufei/JS-Crack-Records) · ★142 · JavaScript — 各大网站逆向demo。企名片、震坤行工业超市、天翼云登录、物超所值、瓜子二手车、马蜂窝、中华诗词库、澳门彩票、药智网、福建省招标投标在线监管平台、全国公共资源交易平台、问卷星、中国人民银行条法司、中华人民共和国公安部、AqiStudy、巨量星图…
2. [chriswangweb/KGData](https://github.com/chriswangweb/KGData) · ★126 · — — 行业知识图谱，关系抽取，数据清洗，ncov，疫情数据，百科，医疗，保险，汽车，垃圾分类，产业链，投资，高考，行业专家圈子，CXO圈子
3. [EasyData/gaokao](https://github.com/EasyData/gaokao) · ★40 · Python — 高考数据爬虫
4. [rainewhk/gaokao](https://github.com/rainewhk/gaokao) · ★39 · Python — 高考试题 datasets 汇总
5. [HK-SHAO/English-Spider](https://github.com/HK-SHAO/English-Spider) · ★28 · Python — 高考英语词频统计与有道翻译爬虫
6. [ZhangYixuan-in-BUPT/gaokao-english-exam-database](https://github.com/ZhangYixuan-in-BUPT/gaokao-english-exam-database) · ★13 · — — 高考英语真题数据库，233套试卷3478题结构化数据
7. [huyue-yue/zhongkao-gaokao-zhenti](https://github.com/huyue-yue/zhongkao-gaokao-zhenti) · ★11 · — — 小初高试卷真题目录 | 中考 zhongkao · 高考 gaokao · 真题 zhenti · past exam papers。按省份 / 城市 / 年级 / 学科 / 年份整理的 1 万+ 条 CSV 索引，覆盖小学初中高中，免注册免会员，来自…
8. [SXUNLP/GCRC](https://github.com/SXUNLP/GCRC) · ★10 · — — [ACL2021] A New Challenging MRC Dataset from Gaokao Chinese for Explainable Evaluation
9. [yunxiaomr/GCRC](https://github.com/yunxiaomr/GCRC) · ★8 · Python — [ACL2021] GCRC: A Gaokao Chinese Reading Comprehension Dataset for Explainable Evaluation
10. [beenhow/ESW](https://github.com/beenhow/ESW) · ★7 · Dart — 高中英语真题词汇分析工具：课标词五级分类、跨年份词频统计、高频词 docx/xlsx 导出｜Windows + Android 双端离线运行
11. [haoruilee/python_spider](https://github.com/haoruilee/python_spider) · ★7 · Jupyter Notebook — 🕷高考成绩爬虫+数据处理
12. [skywalkerLGY/Android-yixue-app](https://github.com/skywalkerLGY/Android-yixue-app) · ★5 · Java — 本系统使用的主要开发语言为Java，html5端开发语言为Vue.js，数据库使用了MySQL，整体架构是基于uni-app+原生Android的混合式开发项目，视频文章信息调用MOCK平台编写的接口，主要实现了考研与高考的在线教育学习平台，在线图书商城…
13. [levitalong/-](https://github.com/levitalong/-) · ★4 · Python — 本项目是一套结构化、高精准的初高中+大学六级开源单词数据库，专为学生备考与开发者二次开发打造，解决市面主流词库杂乱、字段缺失、例句老旧、数据冗余等痛点。词库整合初中、高中、CET-6全阶段核心必考词汇，适配中考、高考、六级考试备考场景，数据经过精细校对…
14. [mengxnn/spider](https://github.com/mengxnn/spider) · ★4 · Python — 掌上高考爬虫
15. [chenowl/Gaokao-Dataset](https://github.com/chenowl/Gaokao-Dataset) · ★3 · — — gaokao dataset of Shanxi Province
16. [mrjokersince1997/Web-Crawler-of-University-Information](https://github.com/mrjokersince1997/Web-Crawler-of-University-Information) · ★3 · Java — 爬取高考数据，并通过 JDBC 存储在数据库。
17. [star1986xk/spider_small_project](https://github.com/star1986xk/spider_small_project) · ★3 · Python — 爬虫小项目：百姓网招聘、房天下二手房、高考网高校信息、天天基金新闻、人民网新闻
18. [januslau62-boop/english-textbook-corpus-public](https://github.com/januslau62-boop/english-textbook-corpus-public) · ★2 · — — 免费、免登录最全最新的初高中英语教材例句库
19. [KuzuryuYaichi-0721/gaokao-question-bank](https://github.com/KuzuryuYaichi-0721/gaokao-question-bank) · ★2 · Python — Open-source Gaokao question-bank pipeline: MIT code + Apache-2.0 2016-2022 dataset.
20. [SangYuhiter/Crawl-Frequent-Question](https://github.com/SangYuhiter/Crawl-Frequent-Question) · ★2 · Python — 抓取阳光高考网，高考咨询问答问题
21. [taomengen/CrawlerArticlesAndSimpleNLP](https://github.com/taomengen/CrawlerArticlesAndSimpleNLP) · ★2 · Python — 爬取高考满分作文，进行中文分词、词性标注和关键词抽取
22. [TsubameHata/gaokao_math_corpus](https://github.com/TsubameHata/gaokao_math_corpus) · ★2 · Python — A dataset of mathematic problems from Chinese Gaokao. Agilized by Codex.
23. [0x00nullnonenil/sxgk-spider](https://github.com/0x00nullnonenil/sxgk-spider) · ★1 · Python — 山西招考网高考成绩爬虫，并导出excel
24. [BaSO4X/gaokao-scraper](https://github.com/BaSO4X/gaokao-scraper) · ★1 · — — gaokao
25. [c4chuan/gaokao-major-xkkm](https://github.com/c4chuan/gaokao-major-xkkm) · ★1 · Python — 阳光高考全国本科专业选科要求爬虫 (Playwright + CDP)
26. [dtcxzyw/NCEEHelper](https://github.com/dtcxzyw/NCEEHelper) · ★1 · C++ — （作者未填写描述；仓库名指向高考主题，主要语言：C++）
27. [gogoore/zvgnqTfe](https://github.com/gogoore/zvgnqTfe) · ★1 · — — 2022应用统计计算机毕设一套 新高考改革下高中教学管理平台的设计与实现（论文+数据库+程序源代码）.zip
28. [HerbCollins/spider2gaokao](https://github.com/HerbCollins/spider2gaokao) · ★1 · PHP — spider to gaokao.com
29. [limuyo/gaokao-math-2027-forecast](https://github.com/limuyo/gaokao-math-2027-forecast) · ★1 · HTML — 2027 广东高考数学 · 选择压轴题十年洞察与预测 ｜ Ten-year insights & forecast of Gaokao math MCQ finale questions (Guangdong, 2017-2026 corpus +…
30. [meoww-bot/gaokao-specialty](https://github.com/meoww-bot/gaokao-specialty) · ★1 · Python — spider of
31. [nafisehkosar44-rgb/gaokao-score-rank-database](https://github.com/nafisehkosar44-rgb/gaokao-score-rank-database) · ★1 · — — 高考一分一段表数据库 - 全国各省市完整数据 | Excel/CSV/SQLite格式可下载使用
32. [pulj26pulj26/word-mystery-games](https://github.com/pulj26pulj26/word-mystery-games) · ★1 · HTML — 把英语词汇表/高考真题短文变成孩子爱玩的剧情闯关网页游戏的生产线——单词剧本杀（四幕剧情+说出咒语+单词徽章+结局证书）与高考真题副本（47 弹闯关+音频三轨）两条产品线，配套语料检索、词频图、音标例句、音频资产全套数据处理。
33. [tearfulDalvik/gaokao-index](https://github.com/tearfulDalvik/gaokao-index) · ★1 · Python — 高考索引爬虫和检索程序
34. [woshiniluge/gaokao](https://github.com/woshiniluge/gaokao) · ★1 · Python — 爬虫
35. [wr960204/gaokao-crawler](https://github.com/wr960204/gaokao-crawler) · ★1 · Python — 高考数据爬取
36. [YiGuMoYan/GaoKaoReptile](https://github.com/YiGuMoYan/GaoKaoReptile) · ★1 · Python — Crawler based on python to obtain professional scores of each school.
37. [a113501/Gaokao-Spider](https://github.com/a113501/Gaokao-Spider) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
38. [Azura582/Prompt-GAOKAO-](https://github.com/Azura582/Prompt-GAOKAO-) · ★0 · Python — Prompt Engineering based on GAOKAO Dataset
39. [boli42338-creator/gaokaoyingyutingliyuyinzhizuo](https://github.com/boli42338-creator/gaokaoyingyutingliyuyinzhizuo) · ★0 · Python — 根据提供的听力语料制作听力音频。
40. [Dosrui78/Gaokaoback](https://github.com/Dosrui78/Gaokaoback) · ★0 · Python — 掌上高考数据采集
41. [GWmodel-Lab/gaokao-eol-clawer](https://github.com/GWmodel-Lab/gaokao-eol-clawer) · ★0 · — — 高考数据爬虫
42. [hackyang/gaokao-crawler](https://github.com/hackyang/gaokao-crawler) · ★0 · Python — 高考数据爬虫 - FastAPI + Scrapling Fetcher 纯 HTTP 爬取阳光高考公开数据
43. [iamlintao/gaokao-universities-data](https://github.com/iamlintao/gaokao-universities-data) · ★0 · — — 全国2919所高校基础数据库 + 详情采集器 + 小红书内容生成器
44. [jknb53/gaokao-scraper](https://github.com/jknb53/gaokao-scraper) · ★0 · HTML — gaokao
45. [JonyKai/gaokao_spider](https://github.com/JonyKai/gaokao_spider) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
46. [Kacha-Chunlei5350/gaokao-scraper](https://github.com/Kacha-Chunlei5350/gaokao-scraper) · ★0 · JavaScript — 高考数据爬虫程序
47. [KuzuryuYaichi-0721/gaokao-question-banks](https://github.com/KuzuryuYaichi-0721/gaokao-question-banks) · ★0 · — — One index and archive for all Gaokao question-bank repositories and datasets.
48. [LeeBuddy-oss/gaokao-vocab-corpus](https://github.com/LeeBuddy-oss/gaokao-vocab-corpus) · ★0 · JavaScript — 高考真题与高中教材课标词汇例句查询站
49. [Leu552/gdiyiaokao](https://github.com/Leu552/gdiyiaokao) · ★0 · Python — 第一高考网大学数据爬虫
50. [liuzjMr/sunshinegaokao](https://github.com/liuzjMr/sunshinegaokao) · ★0 · — — 阳光高考 / CHSI crawler
51. [nafisehkosar44-rgb/gaokao-rank-database](https://github.com/nafisehkosar44-rgb/gaokao-rank-database) · ★0 · — — 高考一分一段表完整数据库 - 全国31省市、多年份、多科类 Excel/CSV/SQLite格式
52. [newbieSY/GaokaoSpider](https://github.com/newbieSY/GaokaoSpider) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
53. [PZQ-ship-it/gaokao_scraper](https://github.com/PZQ-ship-it/gaokao_scraper) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
54. [qtungnui07/scrape-img-gaokao-maybe-it-can-works-another-web-](https://github.com/qtungnui07/scrape-img-gaokao-maybe-it-can-works-another-web-) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
55. [Sam-wang-gh/scrapy-practice](https://github.com/Sam-wang-gh/scrapy-practice) · ★0 · HTML — scrapy-高考爬虫
56. [Savlgoodman/AiGaokaoConsultantSpider](https://github.com/Savlgoodman/AiGaokaoConsultantSpider) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
57. [sue1016/gaokaowang_spider](https://github.com/sue1016/gaokaowang_spider) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
58. [todototry/crawler_gaokao_info](https://github.com/todototry/crawler_gaokao_info) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
59. [x800705/-gaokao](https://github.com/x800705/-gaokao) · ★0 · Python — 可以实现试卷的裁剪，可以将不同的学生的各个题型图片进行分类，可以利用qt，进行对试卷给分，储存在数据库中
60. [Xayah15/gaokao-crawler-helper](https://github.com/Xayah15/gaokao-crawler-helper) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
61. [XiaohongliuSymbol/GK-Data-Harmonizer](https://github.com/XiaohongliuSymbol/GK-Data-Harmonizer) · ★0 · — — A robust ETL pipeline to build the ground-truth dataset for China's Gaokao system. It transforms fragmented, heterogeneous data…
62. [xiaoju888/Crawler](https://github.com/xiaoju888/Crawler) · ★0 · Python — 覆盖其学历段从(小学->初中->高中....->博士后) 额外的成人高考(中外联合办学)
63. [zangzang1985/zangshengxue](https://github.com/zangzang1985/zangshengxue) · ★0 · — — 臧老师·高考升学规划数据库
64. [zexpp5/gaokao_score_crawler](https://github.com/zexpp5/gaokao_score_crawler) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
65. [ZhangYixuan-in-BUPT/gaokao-exam-sentences](https://github.com/ZhangYixuan-in-BUPT/gaokao-exam-sentences) · ★0 · — — 39565条高考英语真题例句结构化数据库，2008-2026年

## 5. 学习工具 / 小程序 / 应用系统

1. [clansty/ClassTools](https://github.com/clansty/ClassTools) · ★157 · Vue — 一个用在班级电脑上面的动态壁纸系统，显示高考倒计时、作业、课程表、值日生等
2. [astrnox/TATAbox](https://github.com/astrnox/TATAbox) · ★93 · JavaScript — 高中生生物学习平台，覆盖高考到竞赛的全链路学习方案
3. [ClassTechStar/High-School-Physics-Chemistry-and-Biology-Study-Bundle](https://github.com/ClassTechStar/High-School-Physics-Chemistry-and-Biology-Study-Bundle) · ★27 · JavaScript — 一个面向广东高考的网页端学习大礼包,涵盖 物理 / 化学 / 生物 / 数学 / 语文 / 英语 六大学科,提供知识体系、常考题型、错题归因、游戏化激励与综合提分工具。所有内容均为 纯前端静态资源
4. [Candlest/ClassBoard](https://github.com/Candlest/ClassBoard) · ★24 · C# — 一款高自由度的，用于显示教学信息的壁纸软件，功能包括高考倒计时、公告栏、以及能够提示当前课程的课程表。
5. [mariotaku/gaokao-countdown](https://github.com/mariotaku/gaokao-countdown) · ★24 · JavaScript — 高考倒计时网页
6. [huangfuzg/yuqingWeb3.24](https://github.com/huangfuzg/yuqingWeb3.24) · ★17 · JavaScript — 高考舆情系统
7. [jxufeTeam/AnalysisScore](https://github.com/jxufeTeam/AnalysisScore) · ★16 · Java — 高考成绩分析系统
8. [Gasolcloudteam/Countdown](https://github.com/Gasolcloudteam/Countdown) · ★9 · CSS — 高考倒计时，支持当前年份高考时间过后，自动切换到下一年继续倒计时。
9. [lc6464/Gaokao-Countdown-ZeppOS](https://github.com/lc6464/Gaokao-Countdown-ZeppOS) · ★9 · JavaScript — 适用于 Zepp OS 的高考倒计时软件。
10. [ldmmyz/CountDown](https://github.com/ldmmyz/CountDown) · ★9 · C++ — 高考倒计时
11. [leslieSie/font-end-53](https://github.com/leslieSie/font-end-53) · ★9 · — — 前端的五年高考三年模拟
12. [inspurer/GaokaoScroeQuery](https://github.com/inspurer/GaokaoScroeQuery) · ★8 · JavaScript — 高考查分小程序源代码
13. [u014427391/ceeprescoms](https://github.com/u014427391/ceeprescoms) · ★8 · C++ — MFC做界面的高考预录数据信息管理系统(C++)
14. [xuanzhi33/countdown](https://github.com/xuanzhi33/countdown) · ★7 · HTML — (html+js) 2023高考倒计时，简约美观，带励志名言。
15. [1161967580/gaokao](https://github.com/1161967580/gaokao) · ★6 · HTML — 高考倒计时网页
16. [Bitsea1/fajian](https://github.com/Bitsea1/fajian) · ★5 · — — 学法减分小程序是一款帮助学生减少考试分数的工具。它通过提供各种学习资源和策略，帮助学生提高考试成绩。
17. [eqvpkbz/Digital-Clock-Countdown](https://github.com/eqvpkbz/Digital-Clock-Countdown) · ★5 · CSS — 用vue实现的Digital Clock 和 2022高考计时器
18. [webplayers/GaoKao](https://github.com/webplayers/GaoKao) · ★5 · JavaScript — react native高考掌上助手
19. [WJHXD1B/gaokao-clock](https://github.com/WJHXD1B/gaokao-clock) · ★5 · PHP — 高考倒计时！2023上网课期间作品 By:LongSir
20. [BackTrackCRoot/TestTimer-For-Android](https://github.com/BackTrackCRoot/TestTimer-For-Android) · ★4 · Java — 安卓小部件高考倒计时
21. [DiamonWoo/wx](https://github.com/DiamonWoo/wx) · ★4 · HTML — 老生常谈网的外宣站和微信站， Laosheng.top 难搜到的好网站。
22. [DoraemonMiku/EnlishSpeech-GuangDong](https://github.com/DoraemonMiku/EnlishSpeech-GuangDong) · ★4 · C# — 广东高考口语APP源代码,由Unity引擎开发
23. [flukier1016/zouyizao](https://github.com/flukier1016/zouyizao) · ★4 · — — 人间走一遭：一款中文人生模拟游戏。投胎、读书、高考、工作、恋爱、变老，一年一回合，每一世都不一样。zouyizao.com
24. [gadfly3173/gaokaoClock](https://github.com/gadfly3173/gaokaoClock) · ★4 · C++ — 这是一个很奇葩的高考倒计时小程序，会在你的桌面右下角生成一个显示白色黑体字的透明窗口，他会给你显示距离下一个高考日所剩余的天数，推荐高三的童鞋使用。该程序使用Qt Creator 4.2.1开发，Qt5。
25. [Jarmaginer/Seewo_Lamp](https://github.com/Jarmaginer/Seewo_Lamp) · ★4 · C# — 在桌面显示高考倒计时、课程表之类的小工具
26. [RockRockWhite/WhiteTimer](https://github.com/RockRockWhite/WhiteTimer) · ★4 · C++ — 一款桌面高考倒计时小工具
27. [SeanDictionary/clock-countdown](https://github.com/SeanDictionary/clock-countdown) · ★4 · Python — 桌面悬浮时钟，附加高考倒计时。
28. [Styunlen/ReminderOfNEMT](https://github.com/Styunlen/ReminderOfNEMT) · ★4 · C++ — 高考倒计时桌面小程序
29. [CJJ1025/Gaokao-Countdown](https://github.com/CJJ1025/Gaokao-Countdown) · ★3 · JavaScript — 高考倒计时网页，晚自习安排按照课表按照玉林一中的来
30. [Dmy-awa/Gaokao-Time](https://github.com/Dmy-awa/Gaokao-Time) · ★3 · CSS — 一款绿色无捆绑的高考倒计时，时间自动更新，可通过Wallpaper Engine部署到班级或学生电脑上，桌面背景采用网络上的随机动漫风景图api，花里胡哨（bushi），集美观与实用为一体，免费、皮实（
31. [qianjunakasumi/FuckGKZTC](https://github.com/qianjunakasumi/FuckGKZTC) · ★3 · JavaScript — 解除高考某某车展开阅读全部的下载 APP 和登录限制
32. [ShengtaoHou/gaokao-forum](https://github.com/ShengtaoHou/gaokao-forum) · ★3 · Java — a spring base gaokao forum
33. [sscx168/gaokao-math-parent-companion](https://github.com/sscx168/gaokao-math-parent-companion) · ★3 · HTML — 家长的高考数学伴学工具
34. [TheJavaNoob/Open312-GradeManager](https://github.com/TheJavaNoob/Open312-GradeManager) · ★3 · Python — 针对新高考3+1+2的考试成绩管理系统
35. [wwqking/The-company-daily-attendance-system](https://github.com/wwqking/The-company-daily-attendance-system) · ★3 · Vue — 基于Spring Boot的公司日常考勤系统，旨在简化和优化企业内部的考勤管理流程，提高考勤数据的准确性和管理效率。系统设计了两种角色：管理员和员工。通过对考勤、请假、工资等模块的管理，系统为企业提供了全面的考勤解决方案，实现了考勤信息的自动化处理和高效管理。
36. [Yuan0-o/OpenCELST](https://github.com/Yuan0-o/OpenCELST) · ★3 · Python — 开源版广东高考英语听说（CELST）全真模拟与训练系统
37. [1067088037/NEMT_Bell](https://github.com/1067088037/NEMT_Bell) · ★2 · Kotlin — 可在Android系统上运行的高考环境铃声模拟器
38. [amiel-org/gaokao-miniapp](https://github.com/amiel-org/gaokao-miniapp) · ★2 · Python — 北京高考择校定位微信小程序，含位次估算、选科筛选与冲稳保推荐。
39. [bmbxwbh/gaokao-guide-web](https://github.com/bmbxwbh/gaokao-guide-web) · ★2 · Kotlin — 蓉城高考指南 - 高考专业收分查询网站
40. [BuBaiMengJ4/BattleForFuture](https://github.com/BuBaiMengJ4/BattleForFuture) · ★2 · C++ — 这是一个适用于高考生的倒计时小工具
41. [deershark/GaoKao](https://github.com/deershark/GaoKao) · ★2 · CSS — 一个采用PHP后端高考倒计时（主要是为了防止偷看高考时的祝词以及获取bing每日图片）
42. [EnderTheCoder/GaoKaoCounter](https://github.com/EnderTheCoder/GaoKaoCounter) · ★2 · JavaScript — A background web page for computer in my class.
43. [FunkLiu/Get-GaoKao-information-by-Python](https://github.com/FunkLiu/Get-GaoKao-information-by-Python) · ★2 · Python — 使用Python的requests库获取高考相关的信息，和高考微信小程序非常相关
44. [GUKE007/gaokao](https://github.com/GUKE007/gaokao) · ★2 · CSS — 倒计时，源码，网页源码
45. [hackler-chan/gaokao-listening](https://github.com/hackler-chan/gaokao-listening) · ★2 · JavaScript — 高考英语听力精练 Web 应用：2021–2024 全国乙卷/新课标Ⅰ卷，逐题精听、听写、跟读
46. [HartLuk/CCS](https://github.com/HartLuk/CCS) · ★2 · Java — 新高考走班排课系统
47. [laoshuikaixue/3100-words-web](https://github.com/laoshuikaixue/3100-words-web) · ★2 · TypeScript — 一个基于高考英语新课程标准3100词的个人背词网站
48. [liuxe66/GaokaoAss](https://github.com/liuxe66/GaokaoAss) · ★2 · Java — 高考AI助手
49. [luoxu1314/2022Countdown](https://github.com/luoxu1314/2022Countdown) · ★2 · C# — 一个桌面上显示2022年高考倒计时并且附加one 一言 每日诗词的小工具
50. [Netrvin/gaokao-countdown](https://github.com/Netrvin/gaokao-countdown) · ★2 · CSS — （作者未填写描述；仓库名指向高考主题，主要语言：CSS）
51. [openclawzhangchong/datika-shengcheng](https://github.com/openclawzhangchong/datika-shengcheng) · ★2 · HTML — 通用答题卡生成器：参照高考/中考英语答题卡版式，支持自定义题量、主客观分面、批量预印条形码准考号、一键导出多页PDF，纯前端单文件离线可用。
52. [PythonSJL/Gaokao](https://github.com/PythonSJL/Gaokao) · ★2 · Python — 由独立开发者“一只水晶兰”倾心打造的考试倒计时软件，坚持无广告、无收费的纯净设计理念，专为全国考生提供高效的备考辅助；它支持涵盖多种选科模式的地区识别及自定义目标，拥有可拖拽置顶的桌面悬浮窗，并创新性地根据剩余时间的紧迫程度呈现从青色到红色的动态视觉反馈…
53. [same4869/NasDapp17](https://github.com/same4869/NasDapp17) · ★2 · JavaScript — 星云链Dapp-高考加油墙
54. [SaraiMorar/InkLex](https://github.com/SaraiMorar/InkLex) · ★2 · TypeScript — 适用于上海高考的语文课内外文言古诗字词记忆小工具
55. [slok2024/yifen](https://github.com/slok2024/yifen) · ★2 · JavaScript — 山东高考一分一段检索与跨年双向换算系统
56. [Tang-Juntao/Moments-Countdown](https://github.com/Tang-Juntao/Moments-Countdown) · ★2 · HTML — uTools 插件：朝夕-倒数日（Moments Countdown）。支持多任务并行倒计时，覆盖日常、活动、备考等场景(如高考、考研、工作节点)，帮你精准把握每个重要时刻。
57. [WXRIW/Gaokao-Countdown](https://github.com/WXRIW/Gaokao-Countdown) · ★2 · C# — Gaokao Countdown App by WXRIW
58. [xiaoyuban1213/gkdjs](https://github.com/xiaoyuban1213/gkdjs) · ★2 · CSS — 高考倒计时
59. [Xuuyuan/score-processor](https://github.com/Xuuyuan/score-processor) · ★2 · Vue — 面向考试成绩处理场景的前端工具 / 支持新高考3+1+2赋分、赋分统计、分组对比、成绩分段表、有效分计算等常见分析流程。
60. [Xzhkk/schoolinformation](https://github.com/Xzhkk/schoolinformation) · ★2 · JavaScript — 高考信息查询系统
61. [AGkite/SISE-NCEE-System](https://github.com/AGkite/SISE-NCEE-System) · ★1 · Java — SISE高考预录数据信息管理系统
62. [allenbyus/openhi](https://github.com/allenbyus/openhi) · ★1 · CSS — 2018高考倒计时，纯html5&CSS3&JS。
63. [aystmjz/gaokaodjs](https://github.com/aystmjz/gaokaodjs) · ★1 · JavaScript — 高考倒计时
64. [B5-Software/zhiyaoxuebusi](https://github.com/B5-Software/zhiyaoxuebusi) · ★1 · TypeScript — 只要学不死，就往死里学：一段从西安高三校园出发的手绘模拟养成故事。
65. [BinbinBian/smartH](https://github.com/BinbinBian/smartH) · ★1 · Java — 这是我在做的一个大题系统, 目标是能够回答高考历史选择题, 我负责的一部分会在这里留存.
66. [buger404/GaokaoScreen](https://github.com/buger404/GaokaoScreen) · ★1 · VBA — 简单高考倒计时顶部栏和待机界面。
67. [caozichen99/gaokao_map](https://github.com/caozichen99/gaokao_map) · ★1 · HTML — 这是一个用于统计高考后大学去向的一个网站,网站暂不支持图片导出,但强在动态网站的效果。网站上有许多不足,后续可能会更新,感谢关注。
68. [ckaorceu/gaokao3500-public](https://github.com/ckaorceu/gaokao3500-public) · ★1 · JavaScript — 高考3500词 — （学习者前端 + 后台）
69. [coder2z/gaokao](https://github.com/coder2z/gaokao) · ★1 · HTML — 高考预测系统
70. [Coloryr/Countdown](https://github.com/Coloryr/Countdown) · ★1 · C# — 一个用于高考倒计时的小玩意
71. [cxylbb/chengji](https://github.com/cxylbb/chengji) · ★1 · — — 成绩查询系统是一款轻量级的高考/中考/普通考试成绩查询管理工具，面向学校和教育机构和个人开发者使用。前台支持考生通过姓名和准考证号查询个人成绩，展示各科明细、总分和位次信息；后台提供考生管理、成绩录入、系统设置和数据统计等功能。系统采用 PHP +…
72. [denghaotiandenghaotian-design/gaokao-six](https://github.com/denghaotiandenghaotian-design/gaokao-six) · ★1 · JavaScript — 高考六科学习辅助系统 · 湖南历史类
73. [dredowyan-byte/poem-wordle](https://github.com/dredowyan-byte/poem-wordle) · ★1 · HTML — 猜一句古诗词的 Wordle：初中版（中考）+ 高中版（高考必背 60 篇），纯前端单文件
74. [flyyang12-rgb/zhixiang_gk_pjt](https://github.com/flyyang12-rgb/zhixiang_gk_pjt) · ★1 · HTML — 知向｜无位次先探索专业，有位次再比较学校。官方证据、专业比较、收藏备注与家庭简报；AI只负责解释。
75. [FZ-ITC/NEMTTimer](https://github.com/FZ-ITC/NEMTTimer) · ★1 · HTML — 一个高考倒计时牌。
76. [Happy-Lucky-Yang/Spatiotemporal_Visualization_of_Gaokao_Data_Analytics](https://github.com/Happy-Lucky-Yang/Spatiotemporal_Visualization_of_Gaokao_Data_Analytics) · ★1 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
77. [Hel1um17/GaoKaoHelper](https://github.com/Hel1um17/GaoKaoHelper) · ★1 · Python — 这是一个高考助手，目前有查分查位次功能
78. [Hoshino-520/gaokao-countdown](https://github.com/Hoshino-520/gaokao-countdown) · ★1 · JavaScript — 高考倒计时，直接显示在桌面，不遮挡其他软件的使用
79. [hufengxiao/chinese-parent](https://github.com/hufengxiao/chinese-parent) · ★1 · JavaScript — 🎮 纯前端深度还原《中国式家长》H5自娱版：原生单页/PWA离线/脑洞日程/特长选秀/高考相亲/百年家族传承
80. [Hypersomnia20/countdown20](https://github.com/Hypersomnia20/countdown20) · ★1 · HTML — 高考倒计时
81. [jamekes355/SATV-Geography-Tool](https://github.com/jamekes355/SATV-Geography-Tool) · ★1 · TypeScript — SATV (Solar Altitude & Timezone Visualizer) 是一个专为高中地理教学和高考备考设计的可视化工具。它通过 3D 地球模型和直观的数据面板，帮助学生和教师轻松理解和计算太阳高度角、地方时、昼夜长短等核心地理考点。
82. [jxyanglinus/GaokaoApplicationSimulator](https://github.com/jxyanglinus/GaokaoApplicationSimulator) · ★1 · C++ — 模拟高考投档系统
83. [klxiaoniu/Days](https://github.com/klxiaoniu/Days) · ★1 · — — 高考倒计时程序
84. [leo-bone/gaokao-app](https://github.com/leo-bone/gaokao-app) · ★1 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
85. [liurunhao/xingaokao](https://github.com/liurunhao/xingaokao) · ★1 · HTML — 基于2018年新高考政策下的学生选课指导网站（beego框架）
86. [liushuang/gaokaoshu](https://github.com/liushuang/gaokaoshu) · ★1 · JavaScript — 高考书网站
87. [lixu10/2024-gaokao](https://github.com/lixu10/2024-gaokao) · ★1 · Hack — 2024高考倒计时html，支持背景图片、背景音乐
88. [LiyifeiG/NeccWxApi](https://github.com/LiyifeiG/NeccWxApi) · ★1 · C# — 万向高考WebApi项目
89. [luoleiyong/gaokao-countdown](https://github.com/luoleiyong/gaokao-countdown) · ★1 · JavaScript — Gaokao countdown desktop pet for Windows
90. [ly-tea/gaokaozhongkaocountdown](https://github.com/ly-tea/gaokaozhongkaocountdown) · ★1 · JavaScript — 自动显示距离高考和中考的倒计时，每年距离高考100天开始显示倒计时，中考结束后3天结束倒计时显示。
91. [median-dxz/uee-countdown](https://github.com/median-dxz/uee-countdown) · ★1 · JavaScript — 高考倒计时动效，基于electron和vue
92. [ming2080/gaokao-countdown](https://github.com/ming2080/gaokao-countdown) · ★1 · HTML — 高考倒计时
93. [mldhao/gaokao-countdown](https://github.com/mldhao/gaokao-countdown) · ★1 · CSS — 简洁的高考倒计时静态网页
94. [Murlors/Happy_coder](https://github.com/Murlors/Happy_coder) · ★1 · C++ — 百题大过关：高考信息技术（?）
95. [mxuexxmy/dream](https://github.com/mxuexxmy/dream) · ★1 · Java — 新高考成绩管理系统
96. [mxuexxmy/dream-mobile-ui](https://github.com/mxuexxmy/dream-mobile-ui) · ★1 · Vue — 新高考成绩管理系统移动端
97. [mxuexxmy/dream-ui](https://github.com/mxuexxmy/dream-ui) · ★1 · Vue — 新高考成绩管理系统前端
98. [ocwy123/wisdom-star-gaokao-application-data-analysis-platform](https://github.com/ocwy123/wisdom-star-gaokao-application-data-analysis-platform) · ★1 · Julia — （作者未填写描述；仓库名指向高考主题，主要语言：Julia）
99. [RDS-youzi/GaokaoCountdown](https://github.com/RDS-youzi/GaokaoCountdown) · ★1 · Python — 为中国2025届高考学生打造的高考倒计时
100. [Rule2026/english-learning](https://github.com/Rule2026/english-learning) · ★1 · HTML — 抗遗忘高考3500词 word learning app (PWA)
101. [School-Robot/YiFenYiDuan](https://github.com/School-Robot/YiFenYiDuan) · ★1 · Python — 基于百度API及掌上高考数据的一分一段表查询工具，可自行修改用于批量处理数据
102. [Smixly/CountdownNCGEE](https://github.com/Smixly/CountdownNCGEE) · ★1 · HTML — 高考倒计时
103. [Sssssystem/CEE-Countdown](https://github.com/Sssssystem/CEE-Countdown) · ★1 · — — 高考倒计时
104. [strangeman-aboy/gaokao-volunteer-APP](https://github.com/strangeman-aboy/gaokao-volunteer-APP) · ★1 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
105. [x157804694/Gaokao_Data_Analysis_System](https://github.com/x157804694/Gaokao_Data_Analysis_System) · ★1 · Java — 高考信息分析系统
106. [Ximencuishui/TimeQuest](https://github.com/Ximencuishui/TimeQuest) · ★1 · TypeScript — 高考自学防呆工具
107. [Yubaozhi/rainmeter_simple-gaokao-countdown](https://github.com/Yubaozhi/rainmeter_simple-gaokao-countdown) · ★1 · — — 极简的Rainmeter倒计时皮肤，包含倒数日、倒数周。适配4K，其它分辨率可以自行调整配置。
108. [ZCX-Priv/GaoKao-Countdown](https://github.com/ZCX-Priv/GaoKao-Countdown) · ★1 · JavaScript — 一个纯粹的、美观精致的高考倒计时应用，为中国高三学子实时展示距离高考的剩余时间。
109. [zingzeu/fuzhounese-gaokao](https://github.com/zingzeu/fuzhounese-gaokao) · ★1 · TypeScript — Mock Gaokao quiz web app to promote Fuzhounese language awareness 真鸟囝 "福州话高考" H5 源代码
110. [12laoli/laolitou-countdown](https://github.com/12laoli/laolitou-countdown) · ★0 · — — 老李头的高考倒计时程序
111. [1908629502/EnglishScoreCalculator](https://github.com/1908629502/EnglishScoreCalculator) · ★0 · Visual Basic 6.0 — 用Visual Basic 6.0做的一个新高考专用英语成绩计算器（大抵）（真没啥好看的）制作始于2024.02.14，完善（？）于2024.03.09。
112. [1998x-stack/GaoKaoWeb](https://github.com/1998x-stack/GaoKaoWeb) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
113. [2190542471/gaokao](https://github.com/2190542471/gaokao) · ★0 · HTML — 学考倒计时
114. [2fh9sy8g4m-code/gaokao-planner](https://github.com/2fh9sy8g4m-code/gaokao-planner) · ★0 · — — 初升高规划工具
115. [3Lanshpo/3lanshpo.github.io](https://github.com/3Lanshpo/3lanshpo.github.io) · ★0 · HTML — 全科导学系统：全科导学 / 硬件工程师导学 / 高考化学虚拟实验室
116. [457299715/DictationPro](https://github.com/457299715/DictationPro) · ★0 · Kotlin — An Android English dictation and vocabulary app with local word bank import, TTS reading, multiple training modes, and an…
117. [495565753-create/college-advisor-web](https://github.com/495565753-create/college-advisor-web) · ★0 · HTML — 高考项目
118. [729482607/gaokao-platform](https://github.com/729482607/gaokao-platform) · ★0 · Java — This is for our gaokao platform.
119. [a896853205/achievement-analysis-com](https://github.com/a896853205/achievement-analysis-com) · ★0 · JavaScript — 高考决策前端
120. [Aaaaarry/countdown-to-gaokao](https://github.com/Aaaaarry/countdown-to-gaokao) · ★0 · JavaScript — 面向高中生的高考与重要考试倒计时，支持自定义目标与每日句子
121. [abfunXiaoYu163/-](https://github.com/abfunXiaoYu163/-) · ★0 · — — 提供了高考倒计时和桌面背景功能，抬头就看到
122. [abu0306/gaokao-classroom-countdown](https://github.com/abu0306/gaokao-classroom-countdown) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
123. [anlinsir/weapp-gaokao](https://github.com/anlinsir/weapp-gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
124. [aopao/cnhackto.github.io](https://github.com/aopao/cnhackto.github.io) · ★0 · CSS — 高考倒计时
125. [Apps-Bay/Gaokao-Website](https://github.com/Apps-Bay/Gaokao-Website) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
126. [ArcticLampyrid/CeePasswordCard](https://github.com/ArcticLampyrid/CeePasswordCard) · ★0 · C# — 高考动态口令卡辅助查询工具
127. [asjdf/esp_clock](https://github.com/asjdf/esp_clock) · ★0 · C++ — 基于esp8266的高考倒计时
128. [Asnakemood/gaokao-countdown](https://github.com/Asnakemood/gaokao-countdown) · ★0 · C# — （作者未填写描述；仓库名指向高考主题，主要语言：C#）
129. [AZhou-Y/gaokao-2033-countdown](https://github.com/AZhou-Y/gaokao-2033-countdown) · ★0 · HTML — 2033 gaokao countdown page
130. [b1024515210me-collab/gaokao-app](https://github.com/b1024515210me-collab/gaokao-app) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
131. [Bais233/GaokaoCountdown](https://github.com/Bais233/GaokaoCountdown) · ★0 · C# — 2028高考倒计时悬浮小工具：透明桌面悬浮窗 + 自定义字体 + 编辑模式
132. [baixiaonan/HTYC](https://github.com/baixiaonan/HTYC) · ★0 · Vue — 高考测试系统样式
133. [balabala314/gaokao_countdown](https://github.com/balabala314/gaokao_countdown) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
134. [bangermian/gaokaoshun](https://github.com/bangermian/gaokaoshun) · ★0 · JavaScript — 一个用来量化大学走向的网页，deepseek编写
135. [bankang18/uni-app-gaokao](https://github.com/bankang18/uni-app-gaokao) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
136. [beifengzg/astrobox-resource-com-qoder-gaokao](https://github.com/beifengzg/astrobox-resource-com-qoder-gaokao) · ★0 · — — AstroBox resource of 备考倒计时
137. [bkdwei/kdTimer](https://github.com/bkdwei/kdTimer) · ★0 · Python — 开机自动提醒多个事件的剩余天数。比如高考倒计时，寿命倒计时。
138. [caichuyang/gaokao-vocab-app](https://github.com/caichuyang/gaokao-vocab-app) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
139. [CaoYongshengcys/gaokao-100days](https://github.com/CaoYongshengcys/gaokao-100days) · ★0 · Python — 高考百日冲刺靶向提分系统
140. [changle8-8/gk1-english-essay](https://github.com/changle8-8/gk1-english-essay) · ★0 · HTML — New Gaokao Paper I English short writing interactive learning app
141. [changle8-8/physics-viz-luke-fj](https://github.com/changle8-8/physics-viz-luke-fj) · ★0 · HTML — 鲁科版物理必修一可视化学习系统 - 结合福建高考
142. [Charleskie/college_school_entrance_info](https://github.com/Charleskie/college_school_entrance_info) · ★0 · HTML — 学生高考信息录入系统
143. [chaseu0/gaokao_springboot_vuejs_nb666](https://github.com/chaseu0/gaokao_springboot_vuejs_nb666) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
144. [chenenke/gaokao2027-p4](https://github.com/chenenke/gaokao2027-p4) · ★0 · C — ESP32-P4-Nano 7-inch Gaokao 2027 countdown & daily study cards: ESP-IDF firmware, built-in 140-card bank, zero-dependency…
145. [ChenRiRin/Countdown2Gaokao](https://github.com/ChenRiRin/Countdown2Gaokao) · ★0 · C++ — 高考倒计时的屏幕保护程序
146. [ChongFeng/MemNet4Gaokao](https://github.com/ChongFeng/MemNet4Gaokao) · ★0 · — — This is a neural network approach with the memory mechanism to answer historical questions from the Gaokao.
147. [cnwhhaha/gk-time-rt](https://github.com/cnwhhaha/gk-time-rt) · ★0 · Rust — 高考倒计时悬浮窗
148. [codehskdog/GK_AI](https://github.com/codehskdog/GK_AI) · ★0 · — — 高考助手
149. [CQXfly/GaokaoApp](https://github.com/CQXfly/GaokaoApp) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
150. [CRayFish07/pro_app_service](https://github.com/CRayFish07/pro_app_service) · ★0 · Java — 高考拇指帮App的后台接口
151. [crazyboycjr/remember-words](https://github.com/crazyboycjr/remember-words) · ★0 · JavaScript — Web app for remembering Gaokao English words -_-b
152. [cup113/G-Score](https://github.com/cup113/G-Score) · ★0 · Svelte — G-Score 考试估分总分置信度模拟器，基于百分位数据与 Monte Carlo 模拟的高考估分工具
153. [Cym20051004/wenyan-zhiyi](https://github.com/Cym20051004/wenyan-zhiyi) · ★0 · TypeScript — 文言文字词全解学习网站｜中小学、高考、考研文言文知识平台
154. [Danielliu2008/Gaokaocountdown](https://github.com/Danielliu2008/Gaokaocountdown) · ★0 · JavaScript — web实现高考倒计时，可做壁纸
155. [Darren238/GaokaoWeb_Test1](https://github.com/Darren238/GaokaoWeb_Test1) · ★0 · — — 测试1
156. [davidxyh/april-gaokao-countdown](https://github.com/davidxyh/april-gaokao-countdown) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
157. [ddfxs/gaokaocountdown](https://github.com/ddfxs/gaokaocountdown) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
158. [dingzhen12138/gaokao-app](https://github.com/dingzhen12138/gaokao-app) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
159. [djskhe/lishi-kaodian](https://github.com/djskhe/lishi-kaodian) · ★0 · HTML — 高中历史考点精讲 · 江苏新高考｜单文件离线网页：95 考点、151 选择题、31 材料题、评分细则对比、75 分钟模拟卷
160. [DKToolSet/.github](https://github.com/DKToolSet/.github) · ★0 · — — 得刻工具(DKToolSet) — 专业在线实用工具平台：彩票大数据分析·竞彩记账本·薪资谈判模拟器·债务优化·贷款计算器·高考查询
161. [dongdaxiaodong/ceepback](https://github.com/dongdaxiaodong/ceepback) · ★0 · Java — 高考查询后端部分
162. [dreamwula/2019-cee](https://github.com/dreamwula/2019-cee) · ★0 · CSS — 长郡查分 - 2019 高考查分助手代码归档
163. [dreemio/gaokao-english-writing-app](https://github.com/dreemio/gaokao-english-writing-app) · ★0 · HTML — 高考英语写作离线 App：应用文与读后续写素材库 + 翻译训练（APK / 单文件网页版）
164. [dxiangwiki/huaqiang-melon-quiz](https://github.com/dxiangwiki/huaqiang-melon-quiz) · ★0 · HTML — 郝哥高考：华强买瓜在线答题系统（单文件 HTML，9 题）
165. [EagleFandel/gaokao-os](https://github.com/EagleFandel/gaokao-os) · ★0 · — — 高考通关秘籍：六科通用学习操作系统（英语完整OS + 数理化语政承重墙SOP）
166. [EffectiveOG/CodeAssistant](https://github.com/EffectiveOG/CodeAssistant) · ★0 · — — 基于LangChain和PyTorch的AI代码助手开发——北京理工大学“高考命题组”软件设计模式作业
167. [Eiddleliu/gaokao](https://github.com/Eiddleliu/gaokao) · ★0 · — — 高考择校系统
168. [eLecCap1taL/GaokaoWeb](https://github.com/eLecCap1taL/GaokaoWeb) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
169. [emmmljc/gaokao-app](https://github.com/emmmljc/gaokao-app) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
170. [estersherwood123-web/english-study-app](https://github.com/estersherwood123-web/english-study-app) · ★0 · — — 助力高考英语
171. [Eternal973/GaokaoCountdownHTML](https://github.com/Eternal973/GaokaoCountdownHTML) · ★0 · HTML — HTML中实现高考倒计时提醒
172. [feelpeace/gaokao-countdown](https://github.com/feelpeace/gaokao-countdown) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
173. [fengz2376/zongping-tong-miniprogram](https://github.com/fengz2376/zongping-tong-miniprogram) · ★0 · JavaScript — 上海高考综合评价AI助手微信小程序
174. [fhzit/astrbot_plugin_gaokao](https://github.com/fhzit/astrbot_plugin_gaokao) · ★0 · Python — AstrBot 插件：每日推送高考倒计时与 UAPIPro 一言
175. [FullDream09/Chinese_gaokao_wallpaper](https://github.com/FullDream09/Chinese_gaokao_wallpaper) · ★0 · Inno Setup — 高考倒计时壁纸
176. [Fuyu2009/_-](https://github.com/Fuyu2009/_-) · ★0 · JavaScript — 选科是高中生学习生涯的重要节点，直接关系到学生自身的未来职业规划和终身发展。在3+1+2高考模式的实际选科过程中，部分学生因不知如何结合“自身优势和兴趣”“未来专业职业规划和需求”与“相关政策变动”等个人与外界因素后作出最有利于自己的选科…
177. [gaokao2728/gaokao-app](https://github.com/gaokao2728/gaokao-app) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
178. [GaryGuaninChina/gaokao-60-poems](https://github.com/GaryGuaninChina/gaokao-60-poems) · ★0 · HTML — 部编版高中语文·高考必背60篇：单文件离线检索网页，类别/朝代/意象/专题/字句/典故/颜色/五感/情绪/句式/通假/一词多义十二路交叉检索。
179. [gdky005/GaoKaoPro](https://github.com/gdky005/GaoKaoPro) · ★0 · Kotlin — GaoKao相关 app
180. [ghostSamu/GaoKaoHelper](https://github.com/ghostSamu/GaoKaoHelper) · ★0 · Objective-C — A APP for GaoKao
181. [h-qihang/bizhi](https://github.com/h-qihang/bizhi) · ★0 · — — 高考倒计时壁纸
182. [han-wang19/Read-out-loud](https://github.com/han-wang19/Read-out-loud) · ★0 · JavaScript — A web app to practise English speaking for Beijing Gaokao
183. [Hanvers/Count_down](https://github.com/Hanvers/Count_down) · ★0 · — — C#编写的高考倒计时程序
184. [Hanvers/CountDown](https://github.com/Hanvers/CountDown) · ★0 · C# — 高考倒计时
185. [happytoshalala/gaokao-fate-community-2026](https://github.com/happytoshalala/gaokao-fate-community-2026) · ★0 · HTML — 小龙虾赋能高三选必1备课尝试
186. [headcat88/gaokao-countdown-wallpaper](https://github.com/headcat88/gaokao-countdown-wallpaper) · ★0 · HTML — 基于 **Lively Wallpaper** 的桌面壁纸页面：屏幕一角显示高考倒计时天数（含"除去周末"），下方轮换显示班主任寄语。所有功能均为纯前端实现（单文件 HTML + 内嵌 JS/CSS），无需安装任何后端环境。适合部署在教室智慧屏上。
187. [hello1699/gaokao-countdown](https://github.com/hello1699/gaokao-countdown) · ★0 · Python — 一个基于 Python、Tkinter 和系统托盘的高考倒计时桌面小工具。 程序会在桌面显示距离下一次高考的剩余时间，并支持窗口拖动、透明度调节、窗口缩放、窗口置顶以及系统托盘控制等功能。
188. [HerbertGao/gaokao_bot_mini_app](https://github.com/HerbertGao/gaokao_bot_mini_app) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
189. [HowCam/DesktopCountDown](https://github.com/HowCam/DesktopCountDown) · ★0 · Python — 桌面倒计时程序，适用于毕业班级中考/高考倒计时。
190. [Hu-868/CTG-2026](https://github.com/Hu-868/CTG-2026) · ★0 · HTML — 2026高考倒计时，Countdown to 2026 Gaokao，简称CTG-2026
191. [huangshulang-chicken/gaokao-app](https://github.com/huangshulang-chicken/gaokao-app) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
192. [huangsulu/gaokao-countdown](https://github.com/huangsulu/gaokao-countdown) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
193. [Hypersomnia20/Countdown](https://github.com/Hypersomnia20/Countdown) · ★0 · — — 高考倒计时
194. [Hypersomnia20/Countdown-d](https://github.com/Hypersomnia20/Countdown-d) · ★0 · HTML — 高考倒计时网页
195. [ischenyu/gaokao-countdown](https://github.com/ischenyu/gaokao-countdown) · ★0 · Vue — 精美的全栈高考倒计时网站，支持留言祝福 + reCAPTCHA 防护 + 后台管理
196. [izhangjy/ECLearn](https://github.com/izhangjy/ECLearn) · ★0 · Dart — 高考英语学习App - Flutter + Riverpod + Drift
197. [JacksonsY/gaokao-clock](https://github.com/JacksonsY/gaokao-clock) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
198. [jaldlsiw/ubti-test](https://github.com/jaldlsiw/ubti-test) · ★0 · — — 高考季大学人格测试，一个纯静态互动测试网站。
199. [jerghy/gaokao-tool](https://github.com/jerghy/gaokao-tool) · ★0 · JavaScript — 高考工具
200. [jerry-271828/xny-tracker](https://github.com/jerry-271828/xny-tracker) · ★0 · HTML — 高考备考课程追踪系统
201. [ji-tai/gaokao-cheer-cpp](https://github.com/ji-tai/gaokao-cheer-cpp) · ★0 · C++ — 一个基于c++的图形化高考加油小程序
202. [jiahaiyang2317-spec/gaokaocountdown](https://github.com/jiahaiyang2317-spec/gaokaocountdown) · ★0 · JavaScript — 26高考倒计时
203. [jjjjjsgrmjjjjj/countdown_of_gaokao_or_zhongkao](https://github.com/jjjjjsgrmjjjjj/countdown_of_gaokao_or_zhongkao) · ★0 · HTML — 中高考倒计时静态网站
204. [jman92893-wq/guoguo-gaokao](https://github.com/jman92893-wq/guoguo-gaokao) · ★0 · — — 🌸 果果的高考倒计时
205. [jony123-dot/gaokao-planner-app](https://github.com/jony123-dot/gaokao-planner-app) · ★0 · HTML — good luck
206. [jvkit/gaokao](https://github.com/jvkit/gaokao) · ★0 · HTML — jvkit.cn 站点备份 /gaokao/
207. [KHLFYY/countdown](https://github.com/KHLFYY/countdown) · ★0 · — — 博客-高考倒计时
208. [Kim-Qian/Gaokao-Countdown](https://github.com/Kim-Qian/Gaokao-Countdown) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
209. [knowledges/gaokaodaren-web-v2.0](https://github.com/knowledges/gaokaodaren-web-v2.0) · ★0 · JavaScript — 高考网站重构框架
210. [kriscn/gaokao-helper](https://github.com/kriscn/gaokao-helper) · ★0 · Python — 高考选校助手 - Gaokao Career Navigator
211. [kxxhhh/daily-mail-automation](https://github.com/kxxhhh/daily-mail-automation) · ★0 · Python — Daily essay material and 2027 Gaokao countdown mail automation
212. [LampLure/gaokao-query](https://github.com/LampLure/gaokao-query) · ★0 · Rust — 高考分析查询系统
213. [lihao9839/gks-app](https://github.com/lihao9839/gks-app) · ★0 · — — 高考说后端服务平台
214. [Linterest/HighTest-FrontEnd](https://github.com/Linterest/HighTest-FrontEnd) · ★0 · HTML — 2018高考测试H5前端
215. [litao980530/learning-analysis-system](https://github.com/litao980530/learning-analysis-system) · ★0 · HTML — 新高考学习分析系统
216. [litina0201/hello-world-2027](https://github.com/litina0201/hello-world-2027) · ★0 · JavaScript — A mobile Gaokao countdown and memory app with daily unlocks, mood logs, photos, short videos, 50-day milestones, and share cards.
217. [liuhongye216/Gaokao-APP](https://github.com/liuhongye216/Gaokao-APP) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
218. [liuqiao666/website-guide](https://github.com/liuqiao666/website-guide) · ★0 · CSS — 高考信息网址导航页面
219. [liutercher/2403ban](https://github.com/liutercher/2403ban) · ★0 · HTML — 班级成绩数字化分析系统，2025 年 9 月至 2026 年 12 月的十次考试数据全部收录，统一按新高考赋分总分 750 分制、特控线 458 分这条口径统计，避免各次成绩标准不一。
220. [lizhipeng2581-boop/gaokao-platform](https://github.com/lizhipeng2581-boop/gaokao-platform) · ★0 · HTML — 1
221. [ljh3452966303-debug/gaokao-recommendation-platform-v2](https://github.com/ljh3452966303-debug/gaokao-recommendation-platform-v2) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
222. [lqjymnl2026/gaokao-prep-assistant](https://github.com/lqjymnl2026/gaokao-prep-assistant) · ★0 · JavaScript — 高考备考助手 · 高二文科·音乐生冲刺（学生端+家长端+三端自适应+游戏化玩法）
223. [lulugta887-lgtm/gaokao2026](https://github.com/lulugta887-lgtm/gaokao2026) · ★0 · HTML — 高考加油网站
224. [Lzy20021010/lzygaokaohelper-v2-admin](https://github.com/Lzy20021010/lzygaokaohelper-v2-admin) · ★0 · Vue — 基于Vue 3（Vben 5）的高招咨询数字化工作平台前端，涵盖考生中心化工作台、考情参数审定等业务UI界面。
225. [m0gwa1/tjcx](https://github.com/m0gwa1/tjcx) · ★0 · HTML — 高考体检查询系统
226. [M1stawn/xiaoying-study-hub](https://github.com/M1stawn/xiaoying-study-hub) · ★0 · HTML — 小颖的高考冲刺进度与随身抽背小工具（由司创建）
227. [macrodd2022/GaoKaoCountdownWidget](https://github.com/macrodd2022/GaoKaoCountdownWidget) · ★0 · Python — Desktop countdown widget only for Gaokao.
228. [manutd219/gaokao-planner](https://github.com/manutd219/gaokao-planner) · ★0 · HTML — 初升高规划工具
229. [mark070108/gaokao-countdown](https://github.com/mark070108/gaokao-countdown) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
230. [mcjc4/trae-memory-card](https://github.com/mcjc4/trae-memory-card) · ★0 · JavaScript — 记忆卡系统 - 高考记忆卡片库
231. [meisaidesinuonen/-](https://github.com/meisaidesinuonen/-) · ★0 · CSS — 浏览器插件，自动为下一次夏季高考倒计时
232. [mico-v/wallpaper-countdown](https://github.com/mico-v/wallpaper-countdown) · ★0 · JavaScript — 高考倒计时,课程倒计时的代码,同步wallpaper
233. [mkih76/gaokao-number](https://github.com/mkih76/gaokao-number) · ★0 · Python — 公考数量关系AI个性化学习系统 — 13种题型精讲 + AI薄弱点诊断 + 个性化学习路径 + 24h Telegram私教
234. [Molly-1647/gaokao-app](https://github.com/Molly-1647/gaokao-app) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
235. [Morxi/QuizMe](https://github.com/Morxi/QuizMe) · ★0 · JavaScript — 一个用来辅助湖北技能高考考生备考的小程序
236. [Mossbird-01/Gaokao-Countdown](https://github.com/Mossbird-01/Gaokao-Countdown) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
237. [mr-cao-web/phoenix-gaokao](https://github.com/mr-cao-web/phoenix-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
238. [mxuexxmy/dream-sql](https://github.com/mxuexxmy/dream-sql) · ★0 · — — 新高考成绩管理系统-SQL
239. [nbcaifeng/zhejiang-gaokao-2026-query](https://github.com/nbcaifeng/zhejiang-gaokao-2026-query) · ★0 · HTML — 2026浙江高考投档线查询网页
240. [ncgzy520/gaokao-countdown](https://github.com/ncgzy520/gaokao-countdown) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
241. [neozhu/gaokao-countdown](https://github.com/neozhu/gaokao-countdown) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
242. [Nightbloo3/gaokao-reading-adaptation](https://github.com/Nightbloo3/gaokao-reading-adaptation) · ★0 · HTML — Gaokao Reading Adaptation Platform
243. [nocol569-cmd/major-questionnaire](https://github.com/nocol569-cmd/major-questionnaire) · ★0 · HTML — 高考择校择专业问卷工具
244. [nori1173-ops/heat-grid](https://github.com/nori1173-ops/heat-grid) · ★0 · Vue — 観測データを空間補間の色補正でカラーコンター描画するVue3ウィジェット（GIS・画像背景、標高考慮対応。匿名化スナップショット）
245. [OneDream2025/AttendaceSystem](https://github.com/OneDream2025/AttendaceSystem) · ★0 · — — 考勤管理系统 企业员工考勤系统-产品需求⽂档 项目概述 开发一个企业内部员工考勤系统，旨在提高考勤管理效率，规范员工出勤行为，自动化考勤统计和报 表生成，减少人工统计错误。
246. [OneDream2025/kaoqin](https://github.com/OneDream2025/kaoqin) · ★0 · HTML — 企业员工考勤系统 项目概述 这是一个企业内部员工考勤系统，旨在提高考勤管理效率，规范员工出勤行为，自动化考勤统计和报 表生成，减少人工统计错误。
247. [PaperCube/CriticalTime](https://github.com/PaperCube/CriticalTime) · ★0 · Java — 中考/高考倒计时牌子的简便替代方案
248. [PeaChi666/Vocabulary-test](https://github.com/PeaChi666/Vocabulary-test) · ★0 · HTML — 高考英语3500词记忆网页
249. [phongm/majorfit](https://github.com/phongm/majorfit) · ★0 · TypeScript — 不看你想成为谁，看你受得了哪种辛苦 —— 按代价而非喜好推荐本科专业
250. [PLA888/PlainCEETimer](https://github.com/PLA888/PlainCEETimer) · ★0 · — — 🔥一个纯粹的高考倒计时⏲️, 适用于 Windows 平台, 支持自定义考试名称和时间等。
251. [poppingAHA/grade-ranking-system](https://github.com/poppingAHA/grade-ranking-system) · ★0 · C++ — C语言实践高考成绩排名系统，功能包括输入考生的信息、修改考生的信息、删除有误的考生信息、按总分成绩进行排名、输入考生的准考证号查询成绩、退出系统。
252. [Pumpkin888666/GaokaoCountdown](https://github.com/Pumpkin888666/GaokaoCountdown) · ★0 · C# — Windows高考倒计时桌面小物件。
253. [PuYun12155/tingjing-listening-hall](https://github.com/PuYun12155/tingjing-listening-hall) · ★0 · HTML — 听境 · 高考听力考场模拟器 —— 完全离线的听力音频“考场劣化”工具，把普通听力音频处理成在教室里通过喇叭播放时可能听到的效果，用于抗干扰训练和考场设备预演。含网页版与安卓安装包。
254. [qdjia/GaoKao-Volunteer-Application-System](https://github.com/qdjia/GaoKao-Volunteer-Application-System) · ★0 · Java — A huaweicloud vibecoding assignment
255. [qiaozihuan/twelve_years](https://github.com/qiaozihuan/twelve_years) · ★0 · JavaScript — 学途十二载 · 3D 成长模拟（小学一年级 → 高考）——纯静态网页游戏，含 31 省高考考区与三档难度、洛谷云存档
256. [qingmoyunran/DailyCheckinEN](https://github.com/qingmoyunran/DailyCheckinEN) · ★0 · — — 高考听力打卡网页
257. [qiyang180/gaokao-score-assistant](https://github.com/qiyang180/gaokao-score-assistant) · ★0 · JavaScript — A Windows desktop app for batch querying and exporting Gaokao scores with Excel and Playwright.
258. [qjaker45-stack/gaokao-english-9-1g-study](https://github.com/qjaker45-stack/gaokao-english-9-1g-study) · ★0 · CSS — 高三英语 9-1（G）翻阅式学习网页
259. [qkaier/china-school-id-photo-specs](https://github.com/qkaier/china-school-id-photo-specs) · ★0 · Python — 2027 中国国家学籍系统/中高考/公考证件照规格参数库、像素毫米 300DPI 换算脚本与 Excel 防丢零采集模板（MIT 开源）
260. [qqclaire-hub/gaokao-advisor](https://github.com/qqclaire-hub/gaokao-advisor) · ★0 · JavaScript — 高考择校参考系统 - 广东省真实数据版
261. [RachelZhang0930/leiqiu-speaking](https://github.com/RachelZhang0930/leiqiu-speaking) · ★0 · HTML — 蕾丘英语 · 上海高考口语机考训练系统 2026-2027
262. [Rah1m2/gaokao_message_platform_backstage](https://github.com/Rah1m2/gaokao_message_platform_backstage) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
263. [redcomet88/F018_gaokao](https://github.com/redcomet88/F018_gaokao) · ★0 · Python — F018 Vue+Flask构建的高考预测可视化系统|带预测算法机器学习
264. [rock97/gaokao-web](https://github.com/rock97/gaokao-web) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
265. [rogers-kain/gaokao-100days](https://github.com/rogers-kain/gaokao-100days) · ★0 · HTML — 距高考还有100天 - 在线网页版
266. [RookieNaraku/gaokao_english_app](https://github.com/RookieNaraku/gaokao_english_app) · ★0 · Dart — gaokao_english_app
267. [RoxyBo/uni-apply-with-gaokao](https://github.com/RoxyBo/uni-apply-with-gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
268. [RS114514/writing-check-911](https://github.com/RS114514/writing-check-911) · ★0 · Vue — 911应用文检查 - Android Material 3 PWA 高考英语应用文自测与限时模拟系统
269. [sensen1234/2026GaoKao_countdown](https://github.com/sensen1234/2026GaoKao_countdown) · ★0 · CSS — 2026高考倒计时（也适用于其他倒计时）
270. [Shiguang-coding/Countdown](https://github.com/Shiguang-coding/Countdown) · ★0 · CSS — 高考倒计时
271. [Shiguang-coding/Countdown1](https://github.com/Shiguang-coding/Countdown1) · ★0 · JavaScript — 高考倒计时
272. [Shiguang-coding/Countdown2](https://github.com/Shiguang-coding/Countdown2) · ★0 · HTML — 高考倒计时
273. [shilijia-siweikongjian/CountDown](https://github.com/shilijia-siweikongjian/CountDown) · ★0 · C# — Windows 桌面高考倒计时浮层：主倒计时 + 多日程、置顶、鼠标穿透、悬浮球，.NET Framework 单 exe 绿色运行
274. [silverljh/gaokaovue](https://github.com/silverljh/gaokaovue) · ★0 · Vue — gaokaovue
275. [SimonWang0000/SimonWang0000.github.io](https://github.com/SimonWang0000/SimonWang0000.github.io) · ★0 · HTML — 模拟河北省高考查分页面
276. [Sirlanri/TNCEE-query-go](https://github.com/Sirlanri/TNCEE-query-go) · ★0 · Go — 高考查询平台的后端，使用go编写
277. [skylee03/zj-gaokao-college-application-helper](https://github.com/skylee03/zj-gaokao-college-application-helper) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
278. [stayHapp/score_collection](https://github.com/stayHapp/score_collection) · ★0 · HTML — 高考数据搜集
279. [Sun-Qing520/Re-solve-study](https://github.com/Sun-Qing520/Re-solve-study) · ★0 · TypeScript — 再解 Re-solve｜高考物理错题复训工具：定位错因，练同类变式，按 1/3/7 天间隔回测。免注册，数据只存本地，可离线使用。
280. [sunxibing114514/gaokao-companion](https://github.com/sunxibing114514/gaokao-companion) · ★0 · C# — M3 风格高考倒计时桌面组件(WPF):数据源JSON倒计时、句子语音搜索、网易云音乐搜索、定时壁纸切换 | Material Design 3 styled Windows desktop companion
281. [sunxibing114514/gaokao-countdown](https://github.com/sunxibing114514/gaokao-countdown) · ★0 · — — 高考倒计时桌面工具:倒计时/句子语音/网易云音乐/定时壁纸
282. [suny-neu/gaokao-essay-miniapp](https://github.com/suny-neu/gaokao-essay-miniapp) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
283. [sw4400957-arch/gaokao-essay-app](https://github.com/sw4400957-arch/gaokao-essay-app) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
284. [swkfk/GaoKao_CountDown](https://github.com/swkfk/GaoKao_CountDown) · ★0 · Python — 显示在桌面顶端中央的高考倒计时，调用Windows API，Win10存在“褪色”bug
285. [Sylvia-Yeung/26-](https://github.com/Sylvia-Yeung/26-) · ★0 · — — 26年高考俄语听力网站html
286. [tan30ontop/Dou-dizhu](https://github.com/tan30ontop/Dou-dizhu) · ★0 · Java — 项目引导学习做的一个游戏，起初是想高考完太无聊了做个游戏，等上大学了可以拿给舍友玩 从java基础一直自学到这个地步，或许有不少设计上的缺陷，欢迎大佬提issue噢！ 前端用vue3+ts 后端是springboot+websocket…
287. [tangsipeng0351-beep/gaokao-countdown](https://github.com/tangsipeng0351-beep/gaokao-countdown) · ★0 · HTML — 高考倒计时 — 根据地区和年份计算高考剩余天数
288. [taraharris19850-arch/primary-math-g3-app](https://github.com/taraharris19850-arch/primary-math-g3-app) · ★0 · JavaScript — 三年级数学专项客户站（公开静态）— iPhone Safari 添加到主屏幕；镜像 gaokao-math-app
289. [Threetree100/GaoKao](https://github.com/Threetree100/GaoKao) · ★0 · — — The web for GaoKao
290. [tony-cloud/arduino_ds3231_sample](https://github.com/tony-cloud/arduino_ds3231_sample) · ★0 · C++ — Arduino使用DS3231作为RTC的高考倒计时例程
291. [touzi111/jiangxi-gaokao-20266](https://github.com/touzi111/jiangxi-gaokao-20266) · ★0 · HTML — 2026江西高考模拟数据统计网页
292. [TryorAgain/-](https://github.com/TryorAgain/-) · ★0 · — — 2028年高考倒计时
293. [uahz/gaokao-error-tracer](https://github.com/uahz/gaokao-error-tracer) · ★0 · HTML — 广东新高考模考错题溯源器（Web 版单文件，可离线使用）
294. [uau9/geography-gaokao](https://github.com/uau9/geography-gaokao) · ★0 · JavaScript — 高考地理在线学习平台 - 2027高考备考工具
295. [unknown-sama-ff/major-panorama](https://github.com/unknown-sama-ff/major-panorama) · ★0 · JavaScript — TRAE SOLO 免费auto模型写的高考选专业网站
296. [Vikingr2023/gaokao-countdown](https://github.com/Vikingr2023/gaokao-countdown) · ★0 · HTML — 高考倒计时 - 猫哥出品
297. [WakiJi/-testpage](https://github.com/WakiJi/-testpage) · ★0 · HTML — 高考倒计时（已弃坑 偶尔诈尸
298. [wangada1/GaoKaoAPP](https://github.com/wangada1/GaoKaoAPP) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
299. [wangzxxx/-](https://github.com/wangzxxx/-) · ★0 · C++ — 基于arduino和1602A的高考倒计时
300. [wanmeime/vocab-challenge-app](https://github.com/wanmeime/vocab-challenge-app) · ★0 · HTML — 高考高频词闯关App - 996个高频词+音效+PWA
301. [WeiXinbang/NCEE-Countdown](https://github.com/WeiXinbang/NCEE-Countdown) · ★0 · C# — 一个简陋的高考倒计时,包含UWP和WPF两种版本
302. [whisper-cyy/gaokao-study](https://github.com/whisper-cyy/gaokao-study) · ★0 · HTML — 高考学习管理系统
303. [Wjhtkj/2028-](https://github.com/Wjhtkj/2028-) · ★0 · CSS — 2028高考倒计时
304. [wodiu188/CEEproject](https://github.com/wodiu188/CEEproject) · ★0 · — — 高考数据统计网站
305. [Wonder-Jam/gaokao-platform](https://github.com/Wonder-Jam/gaokao-platform) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
306. [wsc-sky/web_application_for_gaokao_setence_correction](https://github.com/wsc-sky/web_application_for_gaokao_setence_correction) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
307. [wtfllix/gaokaocountdown](https://github.com/wtfllix/gaokaocountdown) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
308. [WxyDZDgn/coutdown](https://github.com/WxyDZDgn/coutdown) · ★0 · — — 高考倒计时
309. [wyxh2004/manba-gaokao](https://github.com/wyxh2004/manba-gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
310. [xiaoduozhou/QA_System](https://github.com/xiaoduozhou/QA_System) · ★0 · Python — 一个高考地理选择题作答系统。
311. [xiayeyufei/gaokaoproject](https://github.com/xiayeyufei/gaokaoproject) · ★0 · Vue — 第一次上传vue
312. [xiezixin-web/gaokao-predictor](https://github.com/xiezixin-web/gaokao-predictor) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
313. [xuyue101012/Ueec](https://github.com/xuyue101012/Ueec) · ★0 · Python — 一个高考成绩在线转换网站
314. [XY-QXH/hainan-gaokao-guide](https://github.com/XY-QXH/hainan-gaokao-guide) · ★0 · HTML — 海南高考政策宣传门户网站-山西
315. [xym760/gaokaoserver](https://github.com/xym760/gaokaoserver) · ★0 · JavaScript — a serve for Android gaokao app
316. [yang12345428/gaokao-app](https://github.com/yang12345428/gaokao-app) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
317. [yangjiao398-commits/gaokao-math-assistant](https://github.com/yangjiao398-commits/gaokao-math-assistant) · ★0 · TypeScript — ??????????????? Web ?
318. [yaozhang213-lab/gaokao-trial-backend](https://github.com/yaozhang213-lab/gaokao-trial-backend) · ★0 · Python — 高考专业试学-后端
319. [yaozhang213-lab/gaokao-trial-frontend](https://github.com/yaozhang213-lab/gaokao-trial-frontend) · ★0 · HTML — 高考专业试学-后端
320. [ydo625/guide](https://github.com/ydo625/guide) · ★0 · HTML — 一个整合多份万字学长学姐经验、采用玻璃拟态设计、高度交互的响应式网页，帮助高中毕业生从“高考后”到“大学入学”无缝过渡，避开常见陷阱，提前规划大学生涯。
321. [yhwsndbb/A-GaoKaoChengJiChaXun-Web](https://github.com/yhwsndbb/A-GaoKaoChengJiChaXun-Web) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
322. [Yilimmilk/SchoolTools](https://github.com/Yilimmilk/SchoolTools) · ★0 · Java — 高三技能高考自用的一个app
323. [yilixiaomi/gaokao-radar](https://github.com/yilixiaomi/gaokao-radar) · ★0 · — — 高三补给站 · 每日高考简报（静态网页）
324. [youcongxi/science-demo](https://github.com/youcongxi/science-demo) · ★0 · HTML — 高考理科可视化演示工具（网页版）
325. [YpengC/gaokao_dataweb](https://github.com/YpengC/gaokao_dataweb) · ★0 · CSS — （作者未填写描述；仓库名指向高考主题，主要语言：CSS）
326. [yumoii789/Gaokao-Academic-Resources](https://github.com/yumoii789/Gaokao-Academic-Resources) · ★0 · TypeScript — 小墨高考 - AI驱动的学业提升平台 (Standard/Spring Gaokao + Vocabulary Studio)
327. [Yunnglin/GeoQA](https://github.com/Yunnglin/GeoQA) · ★0 · Jupyter Notebook — 高考地理问答系统，题目背景关键词抽取部分代码
328. [Zbr1920410104/achievement-analysis-com](https://github.com/Zbr1920410104/achievement-analysis-com) · ★0 · — — 高考决策前端
329. [zhangjiain/Countdown](https://github.com/zhangjiain/Countdown) · ★0 · JavaScript — 高考生倒计时
330. [zhangjiain/gaokao-countdown-to-HTML-single-page-source-code](https://github.com/zhangjiain/gaokao-countdown-to-HTML-single-page-source-code) · ★0 · HTML — 高考倒计时HTML单页源码以其简洁实用的设计、实时准确的倒计时功能、高度的可定制性和广泛的适用性，成为了备考学子不可或缺的辅助工具。它不仅帮助用户清晰把握备考时间，更在心理上给予一种无形的鞭策，鼓励每一位追梦人珍惜时光，全力以赴。对于寻求提升学习效率…
331. [zhangqian961212/test](https://github.com/zhangqian961212/test) · ★0 · — — 山东省高考报名系统
332. [ZHB338652/gaokao-vocab](https://github.com/ZHB338652/gaokao-vocab) · ★0 · HTML — 高考英语3500词背诵系统
333. [zhuyc123/Zyc.](https://github.com/zhuyc123/Zyc.) · ★0 · JavaScript — 为中国中、高考打造的AI升学 APP
334. [zhxx182/gaokao-countdown](https://github.com/zhxx182/gaokao-countdown) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
335. [ziduzidu/physics-lab-2d](https://github.com/ziduzidu/physics-lab-2d) · ★0 · JavaScript — 高考物理仿真实验室 - 单文件离线版（含微信小程序工程）
336. [zymmiwang/countdowner](https://github.com/zymmiwang/countdowner) · ★0 · — — 高考倒计时小程序

## 6. 资讯 / 资源导航 / 社区

1. [hewguo/gaokao2025](https://github.com/hewguo/gaokao2025) · ★21 · C++ — 高考信息收集及查询
2. [raineblog/whk](https://github.com/raineblog/whk) · ★5 · Python — RainPPR 的文化课博客
3. [Axellwppr/splitter](https://github.com/Axellwppr/splitter) · ★2 · Vue — Zhejiang Gaokao English Listening Segmenter
4. [Clouder0/GaokaoBlog](https://github.com/Clouder0/GaokaoBlog) · ★1 · HTML — Gaokao Related Blog built on OceanPress
5. [dab1024/ListeningTest2021](https://github.com/dab1024/ListeningTest2021) · ★1 · — — 高考听力训练
6. [memset0/gaokao-cheatlist](https://github.com/memset0/gaokao-cheatlist) · ★1 · — — "cheatlists" of my Chinese gaokao subjects, including math, physics and chemistry
7. [CaptainMorch/gyyz.top](https://github.com/CaptainMorch/gyyz.top) · ★0 · Python — 一中自主开发内容平台。现支持月考成绩查询、高考信息聚合功能。
8. [chengzi-06/shiyushe-listening-splitter-releases](https://github.com/chengzi-06/shiyushe-listening-splitter-releases) · ★0 · — — 师愈社 · 高考日语听力工作台：Mac / Windows 安装包、版本说明与软件内更新入口
9. [li7355608/gaokao100_tools](https://github.com/li7355608/gaokao100_tools) · ★0 · Python — 适用于Steam版高考恋爱一百天资源解包与分析
10. [liliuhang/gaokao.yongmukeji.top](https://github.com/liliuhang/gaokao.yongmukeji.top) · ★0 · HTML — 昆象云科技教育资源整合平台
11. [lin/kao](https://github.com/lin/kao) · ★0 · HTML — 2004年黑龙江中考和2007年黑龙江高考相关信息
12. [LINleysh/gaokao-listening](https://github.com/LINleysh/gaokao-listening) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
13. [mcjc4/gaokao-hq](https://github.com/mcjc4/gaokao-hq) · ★0 · HTML — 新人高考总指挥部 · 高考内容门户（信息图/课件/记忆卡/打卡统一入口 + 分面标签体系）
14. [Nancy0205/project_zsjh](https://github.com/Nancy0205/project_zsjh) · ★0 · — — 用于记录高考学生社区的项目
15. [NeoXieChina/CEE-helper](https://github.com/NeoXieChina/CEE-helper) · ★0 · PHP — 由DeepSeek编写的php四川高考信息辅助平台
16. [niedabao1/fuck_gaoKao](https://github.com/niedabao1/fuck_gaoKao) · ★0 · — — 帮助没有资源的学生准备应试教育(初期构想:知识Wiki？)
17. [Noahwei/gaokao-resource-demo](https://github.com/Noahwei/gaokao-resource-demo) · ★0 · JavaScript — 中高考资源管理中心 · 在线演示
18. [RaykinLei/sh-2027-gaokao-bot](https://github.com/RaykinLei/sh-2027-gaokao-bot) · ★0 · Python — 2027高考相关信息[废弃]
19. [StackInk/gaokao](https://github.com/StackInk/gaokao) · ★0 · HTML — 高考的相关专业信息
20. [stevenliy/gaokao-english-listening-practice](https://github.com/stevenliy/gaokao-english-listening-practice) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
21. [yinrongchun/moban](https://github.com/yinrongchun/moban) · ★0 · — — 高考-大学-专家-学生-资讯---平台
22. [zangke/ITTest](https://github.com/zangke/ITTest) · ★0 · Vue — 浙江高考信息技术

## 7. 其他明确高考相关

1. [Icecream-blue-sky/Five-year-algorithm-interview-three-year-simulation](https://github.com/Icecream-blue-sky/Five-year-algorithm-interview-three-year-simulation) · ★796 · — — 算法岗笔试面试大全，励志做算法届的《五年高考，三年模拟》！
2. [L-M-Sherlock/AnkigaokaoTutorial](https://github.com/L-M-Sherlock/AnkigaokaoTutorial) · ★145 · CSS — 一本结合高考的 Anki 入门书
3. [woct0rdho/project-asteria](https://github.com/woct0rdho/project-asteria) · ★47 · TeX — 面向高考学生从入门到进阶的数学与理论物理讲义
4. [HK-SHAO/English-Dictionary](https://github.com/HK-SHAO/English-Dictionary) · ★45 · Python — 高考英语词典工具（Python）
5. [AkagawaTsurunaki/GaoKaoStat](https://github.com/AkagawaTsurunaki/GaoKaoStat) · ★37 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
6. [deekur/gaokao-system](https://github.com/deekur/gaokao-system) · ★22 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
7. [lushuyu/Chi-Wiki](https://github.com/lushuyu/Chi-Wiki) · ★17 · — — A programmer who is not good at Chinese is not a advanced middle school student.
8. [Loping151/XWUIDCollection](https://github.com/Loping151/XWUIDCollection) · ★16 · Python — 鸣潮 XutheringWavesUID 小合集：ww高考 · 五星宾果收集图
9. [achun/JinBang](https://github.com/achun/JinBang) · ★14 · JavaScript — 高考数据统计, 迁移到
10. [lennondotw/poetry-64](https://github.com/lennondotw/poetry-64) · ★14 · — — 高考古诗词 64 篇
11. [wxzher/Python-Crawl-and-Analysis-for-Bilibili-Videos](https://github.com/wxzher/Python-Crawl-and-Analysis-for-Bilibili-Videos) · ★14 · Jupyter Notebook — 此项目为使用python语言对B站高考视频数据进行挖掘和可视化
12. [SChen1024/GaoKao](https://github.com/SChen1024/GaoKao) · ★12 · Jupyter Notebook — （作者未填写描述；仓库名指向高考主题，主要语言：Jupyter Notebook）
13. [gumblex/extract-gk100d](https://github.com/gumblex/extract-gk100d) · ★11 · Python — 高考恋爱一百天解包 / Extract xp3 files of Gaokao Love 100 Days
14. [CCDDKK/python_getScore](https://github.com/CCDDKK/python_getScore) · ★10 · Python — python利用selenium爬取掌上高考网
15. [zhengaq/GAOKAO-Math24](https://github.com/zhengaq/GAOKAO-Math24) · ★10 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
16. [mathprogram/GaokaoMathProgrammingLanguage](https://github.com/mathprogram/GaokaoMathProgrammingLanguage) · ★9 · Jupyter Notebook — 高考数学程序设计
17. [Nativu5/Transform_Grade](https://github.com/Nativu5/Transform_Grade) · ★9 · Python — 利用Python实现山东省新高考等级赋分
18. [SXU-YaxinGuo/GCRC_advRobust](https://github.com/SXU-YaxinGuo/GCRC_advRobust) · ★8 · Python — CCL2023 汉语高考阅读理解对抗鲁棒评测GCRC_advRobust
19. [wu89053/gaokaodjff](https://github.com/wu89053/gaokaodjff) · ★8 · Python — 江苏、湖南等第三批高考新方案等级赋分
20. [iskyzh/AnkiChi_ClassicalChinese](https://github.com/iskyzh/AnkiChi_ClassicalChinese) · ★7 · — — 迟先生的文言实词背诵 Anki Deck
21. [rainewhk/gaokao-chinese](https://github.com/rainewhk/gaokao-chinese) · ★7 · Python — 高考语文
22. [RJcxy/literate-parakeet](https://github.com/RJcxy/literate-parakeet) · ★7 · Python — 上海市教育考试院 中高考批量查询分数
23. [Zay1337-max/word-forest](https://github.com/Zay1337-max/word-forest) · ★6 · HTML — 高中英语背词闯关单文件应用：外研版新课标+高考3500词，零依赖，双击即用
24. [aeilot/GeoWiki](https://github.com/aeilot/GeoWiki) · ★5 · JavaScript — Wiki for High School Geography (Especially for Shanghai students | WIP)
25. [Ezharjan/CompositionGenerator](https://github.com/Ezharjan/CompositionGenerator) · ★5 · JavaScript — Stores here is a very simple GaoKao FullMark Composition Generator of 2020, funny tool to create full mark compositions for…
26. [pollybird/Hengshui_Fonts](https://github.com/pollybird/Hengshui_Fonts) · ★5 · — — 英语衡水手写字体，包含衡水中性笔体和衡水钢笔体两种字体，字型严格按照高考衡水体格式设计，两种字体根据中性笔和钢笔的特征在起笔收笔位置上有细微差别
27. [samuel-li/gaokao-tool](https://github.com/samuel-li/gaokao-tool) · ★5 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
28. [zhh-2000/daily_english_articles](https://github.com/zhh-2000/daily_english_articles) · ★5 · HTML — 高考英语时文学习材料 - 每日更新
29. [ccb1900/word-frequency-count](https://github.com/ccb1900/word-frequency-count) · ★4 · Python — 考研，四六级，中高考词频统计
30. [i5zWolf/NceeCheerAvatarMaker](https://github.com/i5zWolf/NceeCheerAvatarMaker) · ★4 · JavaScript — 2020 泉州五中高考加油头像生成器
31. [ios44first/HighSchoolEnglish](https://github.com/ios44first/HighSchoolEnglish) · ★4 · Objective-C — 高考抢分英语
32. [iskyzh/AnkiChi_English](https://github.com/iskyzh/AnkiChi_English) · ★4 · — — 迟先生的英语翻译背诵 Anki Deck
33. [JQY18/gaokao_volunteer_helper](https://github.com/JQY18/gaokao_volunteer_helper) · ★4 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
34. [LearnAndGrowth/LearnAndGrowth](https://github.com/LearnAndGrowth/LearnAndGrowth) · ★4 · — — 《大学生成长攻略》 --献给大学在读和刚刚高考完的童鞋们
35. [nuoshou681/CEEdbanalyze](https://github.com/nuoshou681/CEEdbanalyze) · ★4 · Vue — 高考数据分析
36. [YucongDuan/DIKWP-Gaokao-ChoiceLab-2026-V1](https://github.com/YucongDuan/DIKWP-Gaokao-ChoiceLab-2026-V1) · ★4 · — — Standalone, offline-first decision-support prototype for 2026 Chinese Gaokao university and major selection.
37. [chuchu114514/gaokao-math-compile-json](https://github.com/chuchu114514/gaokao-math-compile-json) · ★3 · — — 一个json，包含近十年的高考数学题目
38. [cjhleeds-cmd/lsgk](https://github.com/cjhleeds-cmd/lsgk) · ★3 · JavaScript — 全国历史高考各省可选
39. [dateolive/suiji-gaokao-html](https://github.com/dateolive/suiji-gaokao-html) · ★3 · — — 随机生成高考祝福语页面
40. [fb1502/gaokao_2018](https://github.com/fb1502/gaokao_2018) · ★3 · Jupyter Notebook — Tableau visualization of 2018 Gaokao data. 2018年高考数据可视化
41. [FlySky-z/gaokao-analysis](https://github.com/FlySky-z/gaokao-analysis) · ★3 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
42. [Hollisss27/ubti-university-test](https://github.com/Hollisss27/ubti-university-test) · ★3 · HTML — 高考季大学人格测试，测测你是什么 UBTI。
43. [iuming/2019--C](https://github.com/iuming/2019--C) · ★3 · — — 2019年“深圳杯”数学建模挑战赛C题-新高考改革何其难？
44. [leo-fdu/benzene-isomer-generator-gaokao](https://github.com/leo-fdu/benzene-isomer-generator-gaokao) · ★3 · Python — A generator for benzene derivative isomers with functional group constraints using RDKit to solve isomer-related problems in…
45. [memset0/naive-math-problem](https://github.com/memset0/naive-math-problem) · ★3 · JavaScript — naive math problems for *gaokao*, would be daily updated, powered by Markdeep
46. [MucheXD/EasySliceAudioPlayer](https://github.com/MucheXD/EasySliceAudioPlayer) · ★3 · C++ — 高考英语听力自切分播放器 / 本程序将自动分析打开的高考听力音频文件，并为您提供合适的切分，使您可以快速定位并跳转到指定题目。
47. [timguoqk/cloze](https://github.com/timguoqk/cloze) · ★3 · Python — TF models to solve cloze tests in Gaokao
48. [WXaa-aa/xingaokao](https://github.com/WXaa-aa/xingaokao) · ★3 · — — 新高考项目仓库
49. [Xiangrui2026/shit-pool](https://github.com/Xiangrui2026/shit-pool) · ★3 · Rust — 粪池项目, 存储各种竞赛题、高考模拟卷、考研题或者其它内容.
50. [zhenliangHorn/GK_Data](https://github.com/zhenliangHorn/GK_Data) · ★3 · Python — 爬取高考数据
51. [AFObject/Sheeter](https://github.com/AFObject/Sheeter) · ★2 · JavaScript — 高效简洁的高考答题卡生成器
52. [Amenntia/GaoKaoView](https://github.com/Amenntia/GaoKaoView) · ★2 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
53. [asyouwill/zgk-market](https://github.com/asyouwill/zgk-market) · ★2 · Java — 智高考支付项目
54. [caimingye78/gaokaophysics](https://github.com/caimingye78/gaokaophysics) · ★2 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
55. [chennaji/GaokaoSystem](https://github.com/chennaji/GaokaoSystem) · ★2 · CSS — （作者未填写描述；仓库名指向高考主题，主要语言：CSS）
56. [chenxuyaun/gaokao-advisor](https://github.com/chenxuyaun/gaokao-advisor) · ★2 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
57. [Chineseguuys/2026_gaokao_math](https://github.com/Chineseguuys/2026_gaokao_math) · ★2 · — — 2026高考数学卷
58. [frehaiku/gk-card-produce](https://github.com/frehaiku/gk-card-produce) · ★2 · CSS — 一键生成高考准考证
59. [HerbertGao/gaokao_bot](https://github.com/HerbertGao/gaokao_bot) · ★2 · Go — TelegramBot @gaokao_bot
60. [IACASNLPIR/GKHMC](https://github.com/IACASNLPIR/GKHMC) · ★2 · Java — This is the codes of our paper, Which is the Effective Way for Gaokao: Information Retrieval or Neural Networks?
61. [liangjiahewinnie/math2020](https://github.com/liangjiahewinnie/math2020) · ★2 · — — 2020年全国高考数学 2020年河南中考数学
62. [linkkk0/gaokao-score-dashboard](https://github.com/linkkk0/gaokao-score-dashboard) · ★2 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
63. [qiyu0417/26-Gaokao-Advisor](https://github.com/qiyu0417/26-Gaokao-Advisor) · ★2 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
64. [sankuchuari/Num-Sequence-Solution](https://github.com/sankuchuari/Num-Sequence-Solution) · ★2 · TeX — 中&法高考中的数列问题 | Numerical Sequence In Fr&Cn NCEE
65. [sdgedfegw/Gaokao-score-distribution](https://github.com/sdgedfegw/Gaokao-score-distribution) · ★2 · — — A repo of 1101 Gaokao (Chinese SAT equivalent) score distributions from 1996 to 2024.
66. [Shawn-Guo-CN/NN4Gaokao](https://github.com/Shawn-Guo-CN/NN4Gaokao) · ★2 · Python — A series of Neural Network Models aiming to address the History Multiple Choice Questions in Gaokao
67. [shi-confusion/gaokaozyt](https://github.com/shi-confusion/gaokaozyt) · ★2 · — — 2019年4月23日15:42:03 新建
68. [tsing-cv/GaokaoMathBank](https://github.com/tsing-cv/GaokaoMathBank) · ★2 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
69. [twotwo7/git_GaoKaoBang](https://github.com/twotwo7/git_GaoKaoBang) · ★2 · Dart — （作者未填写描述；仓库名指向高考主题，主要语言：Dart）
70. [vfence/gaokaonote](https://github.com/vfence/gaokaonote) · ★2 · — — gaokao notes
71. [weixunkkkkk/gaokao-volunteer-advisor](https://github.com/weixunkkkkk/gaokao-volunteer-advisor) · ★2 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
72. [WindSense/LevelUP](https://github.com/WindSense/LevelUP) · ★2 · — — 中国高考辅助文档
73. [YuxuanWang-CHINA/Success2021](https://github.com/YuxuanWang-CHINA/Success2021) · ★2 · JavaScript — Analyze 2021 New Gaokao Policy of Jiangsu province in China by Python and Node.
74. [yynight-lab/geo3d-from-image](https://github.com/yynight-lab/geo3d-from-image) · ★2 · Python — 从高考立体几何题图自动生成可交互 3D 模型（GLB）
75. [15210003651/gaokaoq](https://github.com/15210003651/gaokaoq) · ★1 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
76. [57cincuentasiete/Lean-Gaokao](https://github.com/57cincuentasiete/Lean-Gaokao) · ★1 · Lean — 對高考真題進行 Lean 形式化驗證。
77. [7000frank/futurepath-event-management](https://github.com/7000frank/futurepath-event-management) · ★1 · Python — A nonprofit Flask event management system for Gaokao guidance lectures, university open days, score-based event discovery, and…
78. [aime4eve/Gaokao-equivalent-score-calculation](https://github.com/aime4eve/Gaokao-equivalent-score-calculation) · ★1 · Python — 25年湖南高考历史类等效分计算
79. [Anthonycount/gaokao-volunteer-skills](https://github.com/Anthonycount/gaokao-volunteer-skills) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
80. [AntiGaokaoImmigration/AntiGaokaoImmigration](https://github.com/AntiGaokaoImmigration/AntiGaokaoImmigration) · ★1 · — — 彻查富源衡水，抵制高考移民
81. [Ata1026/-](https://github.com/Ata1026/-) · ★1 · Python — 2026高考暑假后集成化电路实践尝试
82. [blyenso-del/gaokao-score](https://github.com/blyenso-del/gaokao-score) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
83. [Br1ckman/Analysis-System](https://github.com/Br1ckman/Analysis-System) · ★1 · Java — 用于高考生的择校辅助
84. [Br1ckman/GaoKaoAssistant](https://github.com/Br1ckman/GaoKaoAssistant) · ★1 · Java — 用于高考生的择校辅助
85. [BryceYuuu/gaokao-guide](https://github.com/BryceYuuu/gaokao-guide) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
86. [Business-Unit-for-Gaokao/gaokao-salary](https://github.com/Business-Unit-for-Gaokao/gaokao-salary) · ★1 · JavaScript — 高考专业薪资
87. [caimingye78/gaokaomath](https://github.com/caimingye78/gaokaomath) · ★1 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
88. [canglang-social/gaokao-advisorx](https://github.com/canglang-social/gaokao-advisorx) · ★1 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
89. [ccxxll-112233/ccxxll](https://github.com/ccxxll-112233/ccxxll) · ★1 · — — 新高考
90. [CedrieGuan/gaokaochafen](https://github.com/CedrieGuan/gaokaochafen) · ★1 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
91. [China-ocean001/-gaokaojiayou](https://github.com/China-ocean001/-gaokaojiayou) · ★1 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
92. [Chiu-xaH/Android-Study](https://github.com/Chiu-xaH/Android-Study) · ★1 · Kotlin — Android学习之路，记录从2023高考后的学习历程
93. [CJJ1025/DeskWaterMark](https://github.com/CJJ1025/DeskWaterMark) · ★1 · C++ — 在桌面的右下角显示距离高考的世界，类似嵌入壁纸。
94. [cloudpzx/gaokao-anki-flashcards](https://github.com/cloudpzx/gaokao-anki-flashcards) · ★1 · Python — 高考备考anki制卡
95. [Cocogoat-77/gaokao-continuation-essay-grading](https://github.com/Cocogoat-77/gaokao-continuation-essay-grading) · ★1 · Python — 这个Skill可以帮助老师批改学生的英语读后续写并生成报告
96. [datafilil/gaokao-workbench](https://github.com/datafilil/gaokao-workbench) · ★1 · HTML — 高考自学工作台（页面），数据存于私有仓库 gaokao-workbench-data
97. [DBtxy/dingdang_gaokao](https://github.com/DBtxy/dingdang_gaokao) · ★1 · PHP — （作者未填写描述；仓库名指向高考主题，主要语言：PHP）
98. [devfxg/HeigherEnglishScore](https://github.com/devfxg/HeigherEnglishScore) · ★1 · Objective-C — 高考抢分英语
99. [df-clouds/gaokao_research](https://github.com/df-clouds/gaokao_research) · ★1 · HTML — a research about gaokao
100. [DreamWater-Fu/gaokao-pokemon-matcher](https://github.com/DreamWater-Fu/gaokao-pokemon-matcher) · ★1 · JavaScript — 高考宝可梦匹配器
101. [dyxsga/gaokao-600](https://github.com/dyxsga/gaokao-600) · ★1 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
102. [easonk804/gaokao_agent](https://github.com/easonk804/gaokao_agent) · ★1 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
103. [Esserhao/gaokaoyingyu](https://github.com/Esserhao/gaokaoyingyu) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
104. [franksmith0710/gaokao](https://github.com/franksmith0710/gaokao) · ★1 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
105. [fudannlp16/MathQuestion](https://github.com/fudannlp16/MathQuestion) · ★1 · Java — 高考数学题分成抽样概率题语义标签抽取
106. [gaokao-team/GaokaoNote](https://github.com/gaokao-team/GaokaoNote) · ★1 · JavaScript — Some note for Gaokao.
107. [gaoxiaobei/gaokao-essay-finetune](https://github.com/gaoxiaobei/gaokao-essay-finetune) · ★1 · Python — 用LoRA微调glm-4-9b写高考议论文
108. [halois/beijinggaokaoyazhou-obsidian](https://github.com/halois/beijinggaokaoyazhou-obsidian) · ★1 · — — 北京高考及各区模拟题压轴题分析，请结合obsidian使用
109. [hema-sdzjj/gaokao-volunteer](https://github.com/hema-sdzjj/gaokao-volunteer) · ★1 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
110. [house2008/house-tool](https://github.com/house2008/house-tool) · ★1 · HTML — This is a tool box, including true questions from gaokao, words from cet4/6, pomodoro and national laws. Wish you will love it!
111. [Huterox/Coutdown](https://github.com/Huterox/Coutdown) · ★1 · Python — 一个高中写的高考计时器，给有需要的人😉
112. [hzk3002/GaoKaoMath4Beijing](https://github.com/hzk3002/GaoKaoMath4Beijing) · ★1 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
113. [IDP554/skipschool](https://github.com/IDP554/skipschool) · ★1 · JavaScript — 湖南文理学院(成人高考)自动快速刷课插件
114. [J-sunny/jiNengGaoKao](https://github.com/J-sunny/jiNengGaoKao) · ★1 · Vue — 技能高考
115. [JackieZheng/gaokao-daily-brief](https://github.com/JackieZheng/gaokao-daily-brief) · ★1 · HTML — 高报速递 - 高考升学规划日报（每天更新）
116. [Jonneyso/SeniorStudy](https://github.com/Jonneyso/SeniorStudy) · ★1 · JavaScript — 上海高考名著导读 | 必考篇目与高频考点
117. [kemingde/gaokao-politics-ppt](https://github.com/kemingde/gaokao-politics-ppt) · ★1 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
118. [lamasaga/gaokao-study](https://github.com/lamasaga/gaokao-study) · ★1 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
119. [leenard2017/gaokaozw](https://github.com/leenard2017/gaokaozw) · ★1 · Python — gaokaozuowen_analysis
120. [LEOOOOOOOOOISME/oier-gaokao-recovery-simulator](https://github.com/LEOOOOOOOOOISME/oier-gaokao-recovery-simulator) · ★1 · TypeScript — oier-gaokao-recovery-simulator
121. [liangjiahewinnie/math2003](https://github.com/liangjiahewinnie/math2003) · ★1 · — — 2003年全国高考数学
122. [liangjiahewinnie/math2019](https://github.com/liangjiahewinnie/math2019) · ★1 · — — 2019年全国高考数学 2019年河南中考数学
123. [Lichen455/kaoyuchuti](https://github.com/Lichen455/kaoyuchuti) · ★1 · Python — 一个用python写的小软件，使用了openai的gpt3.5来生成高考题
124. [linkkk0/gaokao-preparing-page](https://github.com/linkkk0/gaokao-preparing-page) · ★1 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
125. [linkkk0/gaokao-score-dashboard-php](https://github.com/linkkk0/gaokao-score-dashboard-php) · ★1 · PHP — 高中成绩折线图php版本
126. [Little1Yuan/GaokaoKan](https://github.com/Little1Yuan/GaokaoKan) · ★1 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
127. [liziyi0914/Gaokao](https://github.com/liziyi0914/Gaokao) · ★1 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
128. [loje/gaokao2017](https://github.com/loje/gaokao2017) · ★1 · CSS — 2017.05高考只是一个开始H5
129. [lushuyu/Gaokao-Core](https://github.com/lushuyu/Gaokao-Core) · ★1 · — — Lu Shuyu's Gaokao Project
130. [lvmou-123/gaokao_school_project](https://github.com/lvmou-123/gaokao_school_project) · ★1 · Java — 使用ai开发的全栈项目
131. [lx0710ustc-droid/gaokao-volunteer-system](https://github.com/lx0710ustc-droid/gaokao-volunteer-system) · ★1 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
132. [maodou1145/LiteTranslate](https://github.com/maodou1145/LiteTranslate) · ★1 · JavaScript — 腕上词典 · HarmonyOS Lite Wearable 离线英汉词典（高考考纲词库 / 中文反查 / 词形联想 / 常考例文 / 自绘键盘）
133. [Math-bai/Gaokao-Mathematics-Learning-Materials](https://github.com/Math-bai/Gaokao-Mathematics-Learning-Materials) · ★1 · TeX — Open Gaokao mathematics learning materials
134. [MouH/sichuan_gaokao](https://github.com/MouH/sichuan_gaokao) · ★1 · — — 2018 四川 高考 一分一段 历史 高校分数 专业分数
135. [NGU258/finger-guessing-game](https://github.com/NGU258/finger-guessing-game) · ★1 · Java — 在高考完之后的那个暑假自觉了JAVA，并突发奇想写了一个有关猜拳的人机互动小游戏，有兴趣可以康康哦~
136. [NGU258/JAVA_HTML_CSS_Mysql](https://github.com/NGU258/JAVA_HTML_CSS_Mysql) · ★1 · — — 一个用JAVA配合html实现与用户界面的增删查改功能喵，虽然也是在高考放暑假的时候写的
137. [Notaccount1234/gaokao_100](https://github.com/Notaccount1234/gaokao_100) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
138. [nth-elementary/GaokaoSpeakingSimulator](https://github.com/nth-elementary/GaokaoSpeakingSimulator) · ★1 · TypeScript — 一个上海高考英语听说模拟器，支持AI批改
139. [onecow701/Classification-framework-and-symbolic-representation-of-the-overall-situation.](https://github.com/onecow701/Classification-framework-and-symbolic-representation-of-the-overall-situation.) · ★1 · — — 北京2020高考21题第三问
140. [otis-go/gaokao_multi-agents](https://github.com/otis-go/gaokao_multi-agents) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
141. [pingwangzixin/paike](https://github.com/pingwangzixin/paike) · ★1 · HTML — 2018新高考排课项目
142. [playeriv65/ACG--Auto-Chronicle-Gaokao](https://github.com/playeriv65/ACG--Auto-Chronicle-Gaokao) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
143. [pz-maker/my_cpu_in_Pycharm](https://github.com/pz-maker/my_cpu_in_Pycharm) · ★1 · Python — 高考后的暑假，从零开始学数字电路，用python造一个能跑的CPU，不知道AI能不能教会我~
144. [qishang/Entrance_Grab_English](https://github.com/qishang/Entrance_Grab_English) · ★1 · Objective-C — 新高考抢分英语
145. [RainyDreams/map-creator](https://github.com/RainyDreams/map-creator) · ★1 · TypeScript — 蹭饭图生成器：聚是一团火，散是满天星。 高考结束后，把全班同学的去向画在一张中国地图上——谁去了哪座城市、哪所大学，一目了然。
146. [reburnw/gaokao-search](https://github.com/reburnw/gaokao-search) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
147. [redp4th/gaokao-aspiration](https://github.com/redp4th/gaokao-aspiration) · ★1 · Java — 2020学年小学期项目
148. [RocketMaDev/AssignMark](https://github.com/RocketMaDev/AssignMark) · ★1 · Java — 浙江省新高考赋分帮助程序 一分一赋
149. [Ruandeleev-cx330/Conic-Solver](https://github.com/Ruandeleev-cx330/Conic-Solver) · ★1 · Python — 我是有病才会在快要高考的时候搞这个
150. [ryanlouc/gaokao_system](https://github.com/ryanlouc/gaokao_system) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
151. [scottli139/beijing-gaokao-score-segments](https://github.com/scottli139/beijing-gaokao-score-segments) · ★1 · — — 北京高考一分一段表 (2023-2025) / Beijing Gaokao Score Segments
152. [Sean-Halford/gaokaoagent](https://github.com/Sean-Halford/gaokaoagent) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
153. [sectum-sempra/GAOKAO](https://github.com/sectum-sempra/GAOKAO) · ★1 · Jupyter Notebook — （作者未填写描述；仓库名指向高考主题，主要语言：Jupyter Notebook）
154. [SenbonFanKageyoshi/smart-counter-island](https://github.com/SenbonFanKageyoshi/smart-counter-island) · ★1 · JavaScript — Smart Counter Island - 教室希沃大屏高考/中考倒数日：iOS 灵动岛风格悬浮窗
155. [serryuer/qa_4_gaokao](https://github.com/serryuer/qa_4_gaokao) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
156. [shenwei0421/gaokao-danci](https://github.com/shenwei0421/gaokao-danci) · ★1 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
157. [Shiguang-coding/gaokao-bless](https://github.com/Shiguang-coding/gaokao-bless) · ★1 · HTML — 高考祝福
158. [shixiong0529/gaokao](https://github.com/shixiong0529/gaokao) · ★1 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
159. [shu254786-prog/mojuan-gaokao](https://github.com/shu254786-prog/mojuan-gaokao) · ★1 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
160. [ShuangfengLiu00/gaokao-3d-geometry-visualizations](https://github.com/ShuangfengLiu00/gaokao-3d-geometry-visualizations) · ★1 · HTML — Interactive 3D geometry/math visualizations for Gaokao and primary school (HTML, self-contained)
161. [sjzy23/gaokao](https://github.com/sjzy23/gaokao) · ★1 · C++ — （作者未填写描述；仓库名指向高考主题，主要语言：C++）
162. [SomeVincentZyuMaths/2025_new_gaokao_2_q14](https://github.com/SomeVincentZyuMaths/2025_new_gaokao_2_q14) · ★1 · Python — 2025 新高考II卷第14题 圆柱内两铁球最大半径：Blender 物理探索 + Manim 推导 + 配音成片
163. [songst/shandonggaokao](https://github.com/songst/shandonggaokao) · ★1 · — — 山东高考大绿本电子版2026
164. [SousekiL/gaokao-competition-analysis](https://github.com/SousekiL/gaokao-competition-analysis) · ★1 · Python — Gaokao competition structure across Chinese provinces · 各省高考竞争格局
165. [star1sm/gaokao](https://github.com/star1sm/gaokao) · ★1 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
166. [tianlandis/gaogao](https://github.com/tianlandis/gaogao) · ★1 · HTML — 2026夏季高考 山东艺术声乐 模拟投档
167. [tongl2/Huiwen_Gaokao_Profile_Photo_2020](https://github.com/tongl2/Huiwen_Gaokao_Profile_Photo_2020) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
168. [Tsukasa-LIE/gaokaotime-v2](https://github.com/Tsukasa-LIE/gaokaotime-v2) · ★1 · CSS — 1
169. [Twisuki/gaokaoav](https://github.com/Twisuki/gaokaoav) · ★1 · CSS — gaokaoav:)
170. [typed-sigterm/gaokao-magic](https://github.com/typed-sigterm/gaokao-magic) · ★1 · Vue — Prefill your Gaokao score!
171. [Unkownman134/GDUT_Bigdata_DV](https://github.com/Unkownman134/GDUT_Bigdata_DV) · ★1 · Python — 广东工业大学大数据期末项目 - 高考数据分析与可视化
172. [uptonking/gaokao-choices-2021](https://github.com/uptonking/gaokao-choices-2021) · ★1 · TypeScript — personal collections of data articles
173. [vipstudying/CollegeProject](https://github.com/vipstudying/CollegeProject) · ★1 · C — 高考自动投档
174. [wangfrances513-hue/gaokao-obsidian-learning-tracker](https://github.com/wangfrances513-hue/gaokao-obsidian-learning-tracker) · ★1 · TypeScript — GAOKAO Learning Tracker for Obsidian. Turn source images and Markdown notes into independent practice across six subjects, with…
175. [waterstars19/GaokaoCheckScore](https://github.com/waterstars19/GaokaoCheckScore) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
176. [wH-yyy/wisdomstar-gaokao-recommender](https://github.com/wH-yyy/wisdomstar-gaokao-recommender) · ★1 · Julia — （作者未填写描述；仓库名指向高考主题，主要语言：Julia）
177. [WXaa-aa/xingaokao_](https://github.com/WXaa-aa/xingaokao_) · ★1 · — — 新高考项目仓库
178. [xiaochenMate/gaokao366touser](https://github.com/xiaochenMate/gaokao366touser) · ★1 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
179. [XiaoFuXin/gaokao-analysis](https://github.com/XiaoFuXin/gaokao-analysis) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
180. [XiaoGeNekidora/GKHelper](https://github.com/XiaoGeNekidora/GKHelper) · ★1 · C# — Desktop Widget For NFLS 2023 Gaokao Class
181. [yangjunvc/Wake](https://github.com/yangjunvc/Wake) · ★1 · Java — android 项目 高考智库
182. [yangziyu2006/Gaokao-maths](https://github.com/yangziyu2006/Gaokao-maths) · ★1 · — — 高考数学题型分类总结及提分方法，仅供参考
183. [Ycsir510/GaoKao](https://github.com/Ycsir510/GaoKao) · ★1 · Python — GaoKao_SVM
184. [yehantian0127-hue/ggb-gaokao-figures](https://github.com/yehantian0127-hue/ggb-gaokao-figures) · ★1 · Python — 把 GeoGebra (.ggb) 批量整理成高考数学配图风格，并导出白底裁边的 PNG 插图
185. [yinxxyy/gaokao-assistant](https://github.com/yinxxyy/gaokao-assistant) · ★1 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
186. [Yiqingss/Gaokao-history-QA](https://github.com/Yiqingss/Gaokao-history-QA) · ★1 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
187. [youmu3993-star/keben-gaokao](https://github.com/youmu3993-star/keben-gaokao) · ★1 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
188. [z15346183030/gaokao-helper](https://github.com/z15346183030/gaokao-helper) · ★1 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
189. [Zheng-314/-](https://github.com/Zheng-314/-) · ★1 · TypeScript — 一个记录高考的胶囊
190. [ZhixinZhang-12/ShandongGaokao-admin-data](https://github.com/ZhixinZhang-12/ShandongGaokao-admin-data) · ★1 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
191. [zhouyijiaren/GaoKaoHelper](https://github.com/zhouyijiaren/GaoKaoHelper) · ★1 · Java — GaoKaoHelper的Java服务端
192. [zhumumu1992/mgaokao](https://github.com/zhumumu1992/mgaokao) · ★1 · CSS — 模拟掌上高考
193. [zmx6999/conic_curve](https://github.com/zmx6999/conic_curve) · ★1 · — — 1990年以来全国高考圆锥曲线大题
194. [zmx6999/math202004](https://github.com/zmx6999/math202004) · ★1 · — — 2020年新高考全国卷I数学
195. [zzy0725/GaoKao2018-DayRecorder](https://github.com/zzy0725/GaoKao2018-DayRecorder) · ★1 · Visual Basic — GaoKao2018-DayRecorder
196. [0805abc/Celebrating-the-End-of-the-Gaokao](https://github.com/0805abc/Celebrating-the-End-of-the-Gaokao) · ★0 · JavaScript — 高考结束庆祝
197. [1052666/hb-gaokao-toudang](https://github.com/1052666/hb-gaokao-toudang) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
198. [1234k-lang/gaokao-zhishiku](https://github.com/1234k-lang/gaokao-zhishiku) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
199. [1234wangtr/Gaokao](https://github.com/1234wangtr/Gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
200. [123542865489/vocab-3200](https://github.com/123542865489/vocab-3200) · ★0 · HTML — 上海高考英语考纲 3200 词 · 单文件背词页
201. [123Q-dotcom/huangnan-gaokao-2026](https://github.com/123Q-dotcom/huangnan-gaokao-2026) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
202. [13030531747/gaokao-major-guide](https://github.com/13030531747/gaokao-major-guide) · ★0 · HTML — 高考理工医专业前景参考
203. [13105304555/gaokao-survey](https://github.com/13105304555/gaokao-survey) · ★0 · HTML — ????????????
204. [1344jdk/Gaokao-Recommand-System](https://github.com/1344jdk/Gaokao-Recommand-System) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
205. [13501550199-wq/Marathon-gaokao-](https://github.com/13501550199-wq/Marathon-gaokao-) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
206. [13888285815/workbuddy-gaokaomath](https://github.com/13888285815/workbuddy-gaokaomath) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
207. [139cy/gaokao-questionnaire](https://github.com/139cy/gaokao-questionnaire) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
208. [15975271912/C_programming](https://github.com/15975271912/C_programming) · ★0 · C++ — C语言 高考成绩排名简单程序实现
209. [16671024818/gaokao](https://github.com/16671024818/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
210. [16671024818/gaokao1](https://github.com/16671024818/gaokao1) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
211. [16671024818/gaokao2](https://github.com/16671024818/gaokao2) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
212. [185www/gaokao-cogengine](https://github.com/185www/gaokao-cogengine) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
213. [18boys/gaokao](https://github.com/18boys/gaokao) · ★0 · Python — 高考题H5
214. [2-gather/gaokao_agent](https://github.com/2-gather/gaokao_agent) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
215. [202012770/GaokaoRS](https://github.com/202012770/GaokaoRS) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
216. [2300738034-bit/gaokao-english-courseware](https://github.com/2300738034-bit/gaokao-english-courseware) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
217. [23406/gaokao-shuangxiu](https://github.com/23406/gaokao-shuangxiu) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
218. [23q-maker/gaokao](https://github.com/23q-maker/gaokao) · ★0 · HTML — 2026??????????
219. [2678r/trhairguide](https://github.com/2678r/trhairguide) · ★0 · HTML — 健身爸爸的土耳其生活记录 | 带娃高考 + 健身 + 植发经验
220. [272252056-maker/gaokao-study](https://github.com/272252056-maker/gaokao-study) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
221. [2993258616-beep/gaokao-recommend-system](https://github.com/2993258616-beep/gaokao-recommend-system) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
222. [2yu-jces/gaokao-literature](https://github.com/2yu-jces/gaokao-literature) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
223. [300g-BoHeYou/shandong-gaokao-2026](https://github.com/300g-BoHeYou/shandong-gaokao-2026) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
224. [3272718552-byte/111](https://github.com/3272718552-byte/111) · ★0 · — — 帮我写一份包含中国高考理科必考的基础知识的表格
225. [3549345984-cloud/-](https://github.com/3549345984-cloud/-) · ★0 · — — 训练高考英语读后续写的AI老师
226. [404698-FDU/BingoSpeaking](https://github.com/404698-FDU/BingoSpeaking) · ★0 · TypeScript — A Shanghai Gaokao English Simulation Test
227. [469910093-ui/gaokao-slides](https://github.com/469910093-ui/gaokao-slides) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
228. [469910093-ui/xiaohongshu-gaokao-slides](https://github.com/469910093-ui/xiaohongshu-gaokao-slides) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
229. [476629677/yantatiming](https://github.com/476629677/yantatiming) · ★0 · — — 用于查询高考成绩
230. [52ny/gaokao-math](https://github.com/52ny/gaokao-math) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
231. [5zjk5/gaokao](https://github.com/5zjk5/gaokao) · ★0 · Jupyter Notebook — （作者未填写描述；仓库名指向高考主题，主要语言：Jupyter Notebook）
232. [64Dianmond/gaokao_parse](https://github.com/64Dianmond/gaokao_parse) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
233. [741311791/project-gaokao](https://github.com/741311791/project-gaokao) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
234. [7guoba740209/fj2026-physics-q16-conveyor](https://github.com/7guoba740209/fj2026-physics-q16-conveyor) · ★0 · HTML — 2026福建高考物理16题 传送带变力F做功动画 · 尤溪一中物理教研组
235. [8482iris/gaokao](https://github.com/8482iris/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
236. [937535828-cyber/gaokao](https://github.com/937535828-cyber/gaokao) · ★0 · JavaScript — 高考
237. [937535828-cyber/gaokao1](https://github.com/937535828-cyber/gaokao1) · ★0 · JavaScript — 高考
238. [96606811/english-hub](https://github.com/96606811/english-hub) · ★0 · HTML — 英语学习台 · 高考英语每日进阶（纯静态单页应用）
239. [984369300/gaokao](https://github.com/984369300/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
240. [a01030916640-spec/gaokao](https://github.com/a01030916640-spec/gaokao) · ★0 · TypeScript — gaokao
241. [a535773929/gaokao_background](https://github.com/a535773929/gaokao_background) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
242. [Achen-Hus/Honchicho-](https://github.com/Achen-Hus/Honchicho-) · ★0 · — — 用来计算高考赋分的skill
243. [ADD574929477/GAOKAO](https://github.com/ADD574929477/GAOKAO) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
244. [admin05/gaokaomath-archive](https://github.com/admin05/gaokaomath-archive) · ★0 · TeX — （作者未填写描述；仓库名指向高考主题，主要语言：TeX）
245. [adrianlinlin/107C3115](https://github.com/adrianlinlin/107C3115) · ★0 · HTML — 高考基礎訓練107C3115班
246. [Ae486/exp_gaokaoHelper](https://github.com/Ae486/exp_gaokaoHelper) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
247. [AGJ-smart/GaokaoRecommendationProj](https://github.com/AGJ-smart/GaokaoRecommendationProj) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
248. [AIdevdoer/gaokao-answer-format-notes](https://github.com/AIdevdoer/gaokao-answer-format-notes) · ★0 · — — Conservative answer-capture documentation for educational prototypes
249. [AIdevdoer/gaokao-practice-field-notes-20260916](https://github.com/AIdevdoer/gaokao-practice-field-notes-20260916) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
250. [Aimee555/gaokao](https://github.com/Aimee555/gaokao) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
251. [AiRobot385/gaokaoScore](https://github.com/AiRobot385/gaokaoScore) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
252. [AITuring/gaokaoChart](https://github.com/AITuring/gaokaoChart) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
253. [aiyisuifeng/gaokao-sprint](https://github.com/aiyisuifeng/gaokao-sprint) · ★0 · HTML — 高考冲刺！像素风高考增量游戏 · 单文件 HTML
254. [ajeshg007/ajeshg007](https://github.com/ajeshg007/ajeshg007) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
255. [ajeshg007/ajeshg007-resources-01](https://github.com/ajeshg007/ajeshg007-resources-01) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
256. [ajeshg007/ajeshg007-resources-03](https://github.com/ajeshg007/ajeshg007-resources-03) · ★0 · — — 媽媽陪兒子高考短劇免費線上播放 - 天短劇庫_獨家高能沉浸式AI短劇 |
257. [ajeshg007/ajeshg007-resources-04](https://github.com/ajeshg007/ajeshg007-resources-04) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
258. [ajeshg007/ajeshg007-resources-06](https://github.com/ajeshg007/ajeshg007-resources-06) · ★0 · — — 媽媽陪兒子高考短劇免費線上播放 - 天短劇庫_獨家高能沉浸式AI短劇 |
259. [ajeshg007/ajeshg007-resources-08](https://github.com/ajeshg007/ajeshg007-resources-08) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
260. [AKCCccc/lab1-gaokao-essay](https://github.com/AKCCccc/lab1-gaokao-essay) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
261. [Akid07317/GaokaoMachineLearning](https://github.com/Akid07317/GaokaoMachineLearning) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
262. [akun666yyds/highschool-runtime](https://github.com/akun666yyds/highschool-runtime) · ★0 · TypeScript — A Chinese gaokao online system.
263. [alen9092/gaokao-volunteer-system](https://github.com/alen9092/gaokao-volunteer-system) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
264. [aleversn/GaoKao_Subjective_BE](https://github.com/aleversn/GaoKao_Subjective_BE) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
265. [aleversn/GaoKao_Subjective_FE](https://github.com/aleversn/GaoKao_Subjective_FE) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
266. [AlexGuyoukonw/gaokao-tracker](https://github.com/AlexGuyoukonw/gaokao-tracker) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
267. [alfred1984422/Multiple-Choice-for-the-gaokao-Chinese-](https://github.com/alfred1984422/Multiple-Choice-for-the-gaokao-Chinese-) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
268. [aliensb/gaokao2](https://github.com/aliensb/gaokao2) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
269. [allenhuang87/gaokao](https://github.com/allenhuang87/gaokao) · ★0 · — — 关于高考的故事
270. [allenwang666666-crypto/gaokao-planner](https://github.com/allenwang666666-crypto/gaokao-planner) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
271. [Amber-Bao/gaokao](https://github.com/Amber-Bao/gaokao) · ★0 · — — gaokaoyuwen
272. [Amenntia/gaokao](https://github.com/Amenntia/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
273. [ameriovenable-cpu/gaokao](https://github.com/ameriovenable-cpu/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
274. [AnastasiaSaoirse/zhaozhishundeqingganfenxi](https://github.com/AnastasiaSaoirse/zhaozhishundeqingganfenxi) · ★0 · — — 基于lda主题模型的机器学习，微博网民对新高考的态度
275. [AndrewWayne/SortForClass_Project](https://github.com/AndrewWayne/SortForClass_Project) · ★0 · — — 浙江七选三高考选课自动排班程序，定二走一
276. [AneryCoft/HebeeaScoresQuery](https://github.com/AneryCoft/HebeeaScoresQuery) · ★0 · Python — 河北高考成绩查询
277. [Anmengfei/gaokaoPC](https://github.com/Anmengfei/gaokaoPC) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
278. [anotherSaberCC/gaokao-vocab](https://github.com/anotherSaberCC/gaokao-vocab) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
279. [ao10201/gaokao](https://github.com/ao10201/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
280. [Arthas-Frost/Gaokao](https://github.com/Arthas-Frost/Gaokao) · ★0 · CSS — （作者未填写描述；仓库名指向高考主题，主要语言：CSS）
281. [asjdf/gaokaocha](https://github.com/asjdf/gaokaocha) · ★0 · Python — 高考查-高考能查了吗?QQ机器人
282. [Asteriya-PhD/pelican-physics](https://github.com/Asteriya-PhD/pelican-physics) · ★0 · HTML — 四象限鹈鹕骑车｜用 37 KB 的单文件 Canvas 动画演绎高考物理，把开普勒第二定律写进 120 BPM 的配乐。
283. [asyouwill/zgk](https://github.com/asyouwill/zgk) · ★0 · — — 智高考项目-代理商分赃及微信支付宝支付
284. [atarcalculator/atarcalculator.cc](https://github.com/atarcalculator/atarcalculator.cc) · ★0 · HTML — Open-source ATAR calculators (HSC, VCE, QCE, SACE, WACE, TCE, SAT/IB/Gaokao/HKDSE-to-ATAR) — built by atarcalculator.cc
285. [attack204/gaokao_new](https://github.com/attack204/gaokao_new) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
286. [Attt01/gaokao](https://github.com/Attt01/gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
287. [augustuGiser/project2](https://github.com/augustuGiser/project2) · ★0 · — — 关于高考
288. [avaluu/gaokao-learning-game](https://github.com/avaluu/gaokao-learning-game) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
289. [azmothyan/azmothyan-resources-10](https://github.com/azmothyan/azmothyan-resources-10) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
290. [AZW24/gaokaoAI](https://github.com/AZW24/gaokaoAI) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
291. [backfind/chengyu-fence](https://github.com/backfind/chengyu-fence) · ★0 · HTML — 本地成语对战小游戏，内含中高考必备成语。
292. [bai565467/math-review](https://github.com/bai565467/math-review) · ★0 · HTML — gaokao review assistant
293. [baidawu/TPACK-24-19](https://github.com/baidawu/TPACK-24-19) · ★0 · — — TPACK在高中课堂的深层应用-以2024高考新课标I卷第19题为例
294. [baidong/learn4gk](https://github.com/baidong/learn4gk) · ★0 · — — 高考学习方案
295. [Baiiugun/Gaokao-Reading-Passage_A-D](https://github.com/Baiiugun/Gaokao-Reading-Passage_A-D) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
296. [Bais233/ClassIslandWordRotation](https://github.com/Bais233/ClassIslandWordRotation) · ★0 · C# — ClassIsland 2.x 插件：每隔固定时间在主界面轮换显示高考英语大纲词条，含中文释义
297. [Bald-guy69/icc-dn6](https://github.com/Bald-guy69/icc-dn6) · ★0 · — — 【等逗比高考结束后继续开发，现在推荐使用ICC-CE】icc .NET6 新时代重置版
298. [Banyan-leaf/one_leaf_knows](https://github.com/Banyan-leaf/one_leaf_knows) · ★0 · Python — 高考后至2026-07-30创建，古法deepseek代码复制粘贴创造，个人知识体系
299. [barbinrabalais572-beep/gaokao-volunteer](https://github.com/barbinrabalais572-beep/gaokao-volunteer) · ★0 · HTML — 高考
300. [BeerButter/my-first-repository](https://github.com/BeerButter/my-first-repository) · ★0 · — — 用来放新高考调研的原始数据
301. [bellsophie926-rgb/cloze-quiz-for-gaokao](https://github.com/bellsophie926-rgb/cloze-quiz-for-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
302. [bellsophie926-rgb/cloze-quiz-for-gaokao-2](https://github.com/bellsophie926-rgb/cloze-quiz-for-gaokao-2) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
303. [bellsophie926-rgb/GAOKAO-Reading_Cloze_Transfer](https://github.com/bellsophie926-rgb/GAOKAO-Reading_Cloze_Transfer) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
304. [berneiceschane381-svg/gaokao-geography](https://github.com/berneiceschane381-svg/gaokao-geography) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
305. [betsyalan/GaokaoDocs](https://github.com/betsyalan/GaokaoDocs) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
306. [big-watermalon/gaokao-training](https://github.com/big-watermalon/gaokao-training) · ★0 · HTML — gaokao training page
307. [BigFu233/workbench](https://github.com/BigFu233/workbench) · ★0 · — — gaokao-workbench
308. [bigPaoSun/gaokao](https://github.com/bigPaoSun/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
309. [bing-tang-hu-lu001/gaokao-map](https://github.com/bing-tang-hu-lu001/gaokao-map) · ★0 · HTML — gaokao
310. [bingwei0929/gaokao.github.io](https://github.com/bingwei0929/gaokao.github.io) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
311. [bingwei0929/gaokao1.github.io](https://github.com/bingwei0929/gaokao1.github.io) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
312. [bingwei0929/my-html.gaokao](https://github.com/bingwei0929/my-html.gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
313. [biyeshejishe/gaokao](https://github.com/biyeshejishe/gaokao) · ★0 · — — 毕业设计
314. [Bliod-Cook/gaokao-timer](https://github.com/Bliod-Cook/gaokao-timer) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
315. [bluefish96666-lab/math-visual-map](https://github.com/bluefish96666-lab/math-visual-map) · ★0 · HTML — 高中数学图形化知识地图（人教 A 版 2019）：按高考考点整理的交互实验
316. [bob57284483-byte/gaokao-volunteer-recommender](https://github.com/bob57284483-byte/gaokao-volunteer-recommender) · ★0 · HTML — gaokao-volunteer-recommender
317. [bobyu89/rn-quiz](https://github.com/bobyu89/rn-quiz) · ★0 · HTML — 護理師國考冒險記 ⚔️ — 台灣護理師國考（專技高考）刷題系統：4,560 題官方考古題 + 每題結構化詳解 + 考點分析，單一 HTML 離線可用
318. [boli42338-creator/gaokaoyingyushijuanzhizuo](https://github.com/boli42338-creator/gaokaoyingyushijuanzhizuo) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
319. [bonly/gk](https://github.com/bonly/gk) · ★0 · HTML — gaokao helper
320. [botonwa83-byte/ChinApex](https://github.com/botonwa83-byte/ChinApex) · ★0 · Swift — 高考语文题分神器
321. [botonwa83-byte/EngApex](https://github.com/botonwa83-byte/EngApex) · ★0 · Swift — 英语高考高分神器
322. [botonwa83-byte/GeogApex](https://github.com/botonwa83-byte/GeogApex) · ★0 · Swift — 地理高考秒杀神器
323. [botonwa83-byte/PolApex](https://github.com/botonwa83-byte/PolApex) · ★0 · Swift — 政治高考秒杀神器
324. [BowenXu1/gaokao-recommend](https://github.com/BowenXu1/gaokao-recommend) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
325. [BowenXu1/Gaokao-Recommendation](https://github.com/BowenXu1/Gaokao-Recommendation) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
326. [BravoPaul/gaokao_back](https://github.com/BravoPaul/gaokao_back) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
327. [bruceglory/GaoKao](https://github.com/bruceglory/GaoKao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
328. [BTStone/gaokao](https://github.com/BTStone/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
329. [Business-Unit-for-Gaokao/.github](https://github.com/Business-Unit-for-Gaokao/.github) · ★0 · — — Business-Unit-for-Gaokao organization profile and repository map
330. [Business-Unit-for-Gaokao/codegen-bot](https://github.com/Business-Unit-for-Gaokao/codegen-bot) · ★0 · Java — Code generation helper scripts for gaokao projects
331. [buzeshouduan/gaokao](https://github.com/buzeshouduan/gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
332. [C-Y-Y-Z/gaokaobaoming](https://github.com/C-Y-Y-Z/gaokaobaoming) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
333. [cai159/-](https://github.com/cai159/-) · ★0 · — — 大风黄色的空间和规范设计的规范科技股份开始的加工房贷款规划的空间规划法都是开股份收到后加工方式的结合更多反馈结果数据的规范建设的官方介绍电话官方数据的恢复高考时应该看到就会被v的进口水果放到几号
334. [Caibutou88/gaokaojiayou](https://github.com/Caibutou88/gaokaojiayou) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
335. [caimingye78/chemistry-first-principles](https://github.com/caimingye78/chemistry-first-principles) · ★0 · HTML — 化学计算的第一性原理 · 从基本守恒到高考压轴题｜12 个互动专题、38 个实验情境、36 道原创题与分步训练
336. [CANMIDO/Gaokao_Task](https://github.com/CANMIDO/Gaokao_Task) · ★0 · Vue — 2024-05集体实习项目
337. [cathyjay/hubei-gaokao-volunteer-2026](https://github.com/cathyjay/hubei-gaokao-volunteer-2026) · ★0 · Python — Private 2026 Hubei gaokao volunteer planning data and decision log
338. [cc2562/gaokao](https://github.com/cc2562/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
339. [cccdev/gaokao-antd-pro](https://github.com/cccdev/gaokao-antd-pro) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
340. [CCharlie-xiu/gaokao](https://github.com/CCharlie-xiu/gaokao) · ★0 · HTML — gaokao
341. [ccheng7-1/gaokao-volunteer](https://github.com/ccheng7-1/gaokao-volunteer) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
342. [cegg04203-coder/wywsc](https://github.com/cegg04203-coder/wywsc) · ★0 · HTML — 文言实词博物馆 · 高考120个文言实词互动剧场
343. [changhuawei222/gaokao](https://github.com/changhuawei222/gaokao) · ★0 · PHP — （作者未填写描述；仓库名指向高考主题，主要语言：PHP）
344. [changinglu92/gaosan47-zige-shenbao](https://github.com/changinglu92/gaosan47-zige-shenbao) · ★0 · JavaScript — 高三47班高考资格申报查询
345. [changle8-8/gk1-english-longsentence](https://github.com/changle8-8/gk1-english-longsentence) · ★0 · HTML — New Gaokao Paper I English long sentence analysis interactive tutorial
346. [changxinle/gaokao](https://github.com/changxinle/gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
347. [chaochaoxiaochao/gaokao-employment-site](https://github.com/chaochaoxiaochao/gaokao-employment-site) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
348. [chaseu0/gaokao_python_spark_flink_lstm_rec2023_nb666](https://github.com/chaseu0/gaokao_python_spark_flink_lstm_rec2023_nb666) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
349. [chatZCH/heguangshixing](https://github.com/chatZCH/heguangshixing) · ★0 · JavaScript — Heguang Shixing - Gaokao/Zhongkao math problem bank (static site)
350. [chc351245-hub/gaokao--system](https://github.com/chc351245-hub/gaokao--system) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
351. [chc351245-hub/gaokao-system](https://github.com/chc351245-hub/gaokao-system) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
352. [chc351245-hub/Gaokao2](https://github.com/chc351245-hub/Gaokao2) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
353. [chen200006/math-question-studio](https://github.com/chen200006/math-question-studio) · ★0 · — — 高中数学命题工作台 · 人教A版 广东新高考结构
354. [chenchlsh/SJTU-advertisingSystem](https://github.com/chenchlsh/SJTU-advertisingSystem) · ★0 · Python — This system uses NLP and it is based on repository "NLP4advertising", aiming at helping high school students to know more about…
355. [chenfeng7777/gaokao](https://github.com/chenfeng7777/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
356. [chengjie220/gaokao-zhufu](https://github.com/chengjie220/gaokao-zhufu) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
357. [Chengzhier/gaokao.chs](https://github.com/Chengzhier/gaokao.chs) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
358. [chenshaokang789/gaokao-aim](https://github.com/chenshaokang789/gaokao-aim) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
359. [chensubai/gaokaomini](https://github.com/chensubai/gaokaomini) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
360. [chenzhan20050128/GaokaoSFT](https://github.com/chenzhan20050128/GaokaoSFT) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
361. [Chick-Gu/gaokao](https://github.com/Chick-Gu/gaokao) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
362. [ChinoArror/gaokao-english-grader-1](https://github.com/ChinoArror/gaokao-english-grader-1) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
363. [chiro2001/Fighting](https://github.com/chiro2001/Fighting) · ★0 · Python — 柳铁一中创客汇2019年度100天高考加油视频代码
364. [chiro2001/Fighting2019](https://github.com/chiro2001/Fighting2019) · ★0 · Python — 生成一个高考加油的图片
365. [Christinayuan2023/-](https://github.com/Christinayuan2023/-) · ★0 · — — 关于我弟高中竞赛选哪一个竞赛达到最高性价比，在目标分数下尽可能选择高考的热门专业。
366. [Chu-Junjie/gaokao_quest](https://github.com/Chu-Junjie/gaokao_quest) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
367. [chubohan31-netizen/physics-lab](https://github.com/chubohan31-netizen/physics-lab) · ★0 · JavaScript — 物理引擎 · Physics Lab｜高中物理互动模型、三维实验与高考选题
368. [chunaizhanshiliuhsao/66poems](https://github.com/chunaizhanshiliuhsao/66poems) · ★0 · — — ”溪边白鹭，来吾告汝：“溪里鱼儿堪数。主人怜汝汝怜鱼，要物我欣然一处。“”送君别有八月秋，飒飒芦花复益愁。云帆望远不相见，日暮长江空自流。“这些灵动深情的诗句全部出自20-25年的高考语文原题。高三做过太多诗歌题…
369. [cibimo/ShandongConvertScore](https://github.com/cibimo/ShandongConvertScore) · ★0 · Python — 山东省新高考赋分
370. [Cici1874/gaokao-words](https://github.com/Cici1874/gaokao-words) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
371. [ciniamilbourne-afk/gaokao-test](https://github.com/ciniamilbourne-afk/gaokao-test) · ★0 · HTML — 2026高考青春复盘测试
372. [ck7-base/gaokao](https://github.com/ck7-base/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
373. [claos-boop/gaokao123](https://github.com/claos-boop/gaokao123) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
374. [clinecoming/gaokao-volunteer-v2](https://github.com/clinecoming/gaokao-volunteer-v2) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
375. [cling1505-lang/gaokao-major-volunteer](https://github.com/cling1505-lang/gaokao-major-volunteer) · ★0 · Shell — （作者未填写描述；仓库名指向高考主题，主要语言：Shell）
376. [CMinor629/anhui-gaokao-system](https://github.com/CMinor629/anhui-gaokao-system) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
377. [cny0824/gaokao](https://github.com/cny0824/gaokao) · ★0 · — — gaokaogame
378. [codeBigPumpkin/gaokao](https://github.com/codeBigPumpkin/gaokao) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
379. [CodeLink07/XJWW](https://github.com/CodeLink07/XJWW) · ★0 · JavaScript — 过去四年高考一分一段表用于查询排名
380. [codengseam/gaokaozhinan](https://github.com/codengseam/gaokaozhinan) · ★0 · HTML — 高考指南
381. [coffee2026/gaokao](https://github.com/coffee2026/gaokao) · ★0 · HTML — gaokao
382. [CollegeEntrance/college-entrance](https://github.com/CollegeEntrance/college-entrance) · ★0 · — — 大学之门，为高考服务！
383. [conan4869/NCEE-math](https://github.com/conan4869/NCEE-math) · ★0 · — — 随便做做高考数学题
384. [conch306/wenke-daily](https://github.com/conch306/wenke-daily) · ★0 · HTML — 新高考文科生每日工作台 PWA
385. [connectedGraph/gaokao-285](https://github.com/connectedGraph/gaokao-285) · ★0 · TypeScript — gaokao 285
386. [CooolWolf/gaokao-function-explorer](https://github.com/CooolWolf/gaokao-function-explorer) · ★0 · HTML — gaokao-function-explorer math
387. [coralyoing/gaokao-2015](https://github.com/coralyoing/gaokao-2015) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
388. [CQXfly/gaokaoServer](https://github.com/CQXfly/gaokaoServer) · ★0 · TypeScript — search china university enroll score , provide api for client
389. [CrazyRock114/gaokao_minimax](https://github.com/CrazyRock114/gaokao_minimax) · ★0 · TeX — （作者未填写描述；仓库名指向高考主题，主要语言：TeX）
390. [CrazyRock114/gaokaoMath_gemini](https://github.com/CrazyRock114/gaokaoMath_gemini) · ★0 · TeX — （作者未填写描述；仓库名指向高考主题，主要语言：TeX）
391. [criel2019/student-hub](https://github.com/criel2019/student-hub) · ★0 · HTML — Free study materials for Indian and Chinese students - JEE, NEET, UPSC, Gaokao, IELTS
392. [cryptogun/grade_distribution](https://github.com/cryptogun/grade_distribution) · ★0 · Python — 高考分数分布
393. [cuiqs/gaokao](https://github.com/cuiqs/gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
394. [CuiTingXu/gaokao-data-analysis](https://github.com/CuiTingXu/gaokao-data-analysis) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
395. [CuminCom/gaokao-volunteer-tool](https://github.com/CuminCom/gaokao-volunteer-tool) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
396. [Cunning-Carp/Japanese-for-the-Gaokao](https://github.com/Cunning-Carp/Japanese-for-the-Gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
397. [CupOfLaugh/gaokao-analysis](https://github.com/CupOfLaugh/gaokao-analysis) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
398. [czt6666/gaokao](https://github.com/czt6666/gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
399. [dadream/gaokao](https://github.com/dadream/gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
400. [dahisea/Hunan-gaokao-score-started](https://github.com/dahisea/Hunan-gaokao-score-started) · ★0 · Python — 湖南高考分数查询开启了吗
401. [DAIMAcola/zjgk](https://github.com/DAIMAcola/zjgk) · ★0 · HTML — 适用于广东省职教高考考试
402. [daligao/major-vote-cn-selector](https://github.com/daligao/major-vote-cn-selector) · ★0 · HTML — Chinese College Major Selector - 757 majors voting tool
403. [Damascus-77/gaokao-practice](https://github.com/Damascus-77/gaokao-practice) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
404. [dangqi621/gaokao-plan](https://github.com/dangqi621/gaokao-plan) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
405. [dangqi621/gaokaoplan](https://github.com/dangqi621/gaokaoplan) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
406. [dany-xu/Gaokao_Major_Selection_Recommendation_System](https://github.com/dany-xu/Gaokao_Major_Selection_Recommendation_System) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
407. [davidweimd/gd-gaokao](https://github.com/davidweimd/gd-gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
408. [DavidYordan/GaokaoAnalytics](https://github.com/DavidYordan/GaokaoAnalytics) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
409. [davy2004cn/gaokao-vocabulary-miniprogram](https://github.com/davy2004cn/gaokao-vocabulary-miniprogram) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
410. [dayhaha/gaokao](https://github.com/dayhaha/gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
411. [Dean0016-Chelorsh/gaokao-english](https://github.com/Dean0016-Chelorsh/gaokao-english) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
412. [DEIT-2020/Gaokao](https://github.com/DEIT-2020/Gaokao) · ★0 · Dart — （作者未填写描述；仓库名指向高考主题，主要语言：Dart）
413. [Deng-m1/time-garden-landing](https://github.com/Deng-m1/time-garden-landing) · ★0 · JavaScript — 时间花园 · 高考季营销页（Time Garden landing page）
414. [dengwc/GaoKao-pron-system](https://github.com/dengwc/GaoKao-pron-system) · ★0 · Python — Pron System for GaoKao
415. [dengwc/GaoKao-Select_term-system](https://github.com/dengwc/GaoKao-Select_term-system) · ★0 · Python — Select term system for Gaokao
416. [dennis940/Gaokao-Visual-decision-making-system](https://github.com/dennis940/Gaokao-Visual-decision-making-system) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
417. [devtommy2/gaokao](https://github.com/devtommy2/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
418. [devtommy2/ssm_gaokao](https://github.com/devtommy2/ssm_gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
419. [Dharmachi/gaokao-incline-friction-demo](https://github.com/Dharmachi/gaokao-incline-friction-demo) · ★0 · HTML — 高中物理：斜面挡板与传送带相对滑动互动讲解
420. [Dharmachi/gaokao-lessons](https://github.com/Dharmachi/gaokao-lessons) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
421. [DIDIREN00/gaokao](https://github.com/DIDIREN00/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
422. [DIDIREN00/gaokao2](https://github.com/DIDIREN00/gaokao2) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
423. [ding574/gaokao-essay](https://github.com/ding574/gaokao-essay) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
424. [dingguijin/gaokao_addons](https://github.com/dingguijin/gaokao_addons) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
425. [diqitian191-png/gaokao-learning](https://github.com/diqitian191-png/gaokao-learning) · ★0 · JavaScript — 高考全学科学习平台，包含高中各科与日语学习功能
426. [dliu-com/gaokao](https://github.com/dliu-com/gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
427. [DLWhenry/gaokaotianbao](https://github.com/DLWhenry/gaokaotianbao) · ★0 · HTML — gaokao tian bao ce shi
428. [docsify001/gaokao-consulting](https://github.com/docsify001/gaokao-consulting) · ★0 · TypeScript — 通过AI为用户提供高考咨询
429. [domoyo399-byte/gaokao-russian](https://github.com/domoyo399-byte/gaokao-russian) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
430. [DongleSu/GaoKaoMajor_Match](https://github.com/DongleSu/GaoKaoMajor_Match) · ★0 · HTML — 霍兰德职业测试
431. [DuanYanYu/xgk2](https://github.com/DuanYanYu/xgk2) · ★0 · — — 项目管理新高考项目
432. [duduge1/gaokao](https://github.com/duduge1/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
433. [duduk233/EGEsamplemix-2021GAOKAOJIAYOU](https://github.com/duduk233/EGEsamplemix-2021GAOKAOJIAYOU) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
434. [dulaine/GaokaoServer](https://github.com/dulaine/GaokaoServer) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
435. [duongchuang/mysite](https://github.com/duongchuang/mysite) · ★0 · — — 高考模型设置已完成
436. [dxdd/git-github.com-dxdd-gaokao-preferences-submission](https://github.com/dxdd/git-github.com-dxdd-gaokao-preferences-submission) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
437. [dxdd/https-github.com-dxdd-gaokao-preferences-submission](https://github.com/dxdd/https-github.com-dxdd-gaokao-preferences-submission) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
438. [dymx101/gaokao-english](https://github.com/dymx101/gaokao-english) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
439. [dymx101/gaokao-math-system](https://github.com/dymx101/gaokao-math-system) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
440. [dyq-dyq/AI4MathinGaokao](https://github.com/dyq-dyq/AI4MathinGaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
441. [eagles125/china-birth-gaokao](https://github.com/eagles125/china-birth-gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
442. [edmandcui/gaokao-advisor](https://github.com/edmandcui/gaokao-advisor) · ★0 · — — 高考规划建议Skills
443. [edwardmah007-hue/gaokao-tiku](https://github.com/edwardmah007-hue/gaokao-tiku) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
444. [Eggg0771/GaoKaoFront](https://github.com/Eggg0771/GaoKaoFront) · ★0 · Vue — front end
445. [Eiddleliu/gaokao-advisor](https://github.com/Eiddleliu/gaokao-advisor) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
446. [ej2793613462-beep/zhejiang-history-timeline-2027](https://github.com/ej2793613462-beep/zhejiang-history-timeline-2027) · ★0 · — — 2027届浙江高考历史中外发展对照时间轴，含A4打印版与Excel底稿
447. [elainaa/gaokao](https://github.com/elainaa/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
448. [elyreberin/elyreberin](https://github.com/elyreberin/elyreberin) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
449. [elyreberin/elyreberin-resources-01](https://github.com/elyreberin/elyreberin-resources-01) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
450. [elyreberin/elyreberin-resources-03](https://github.com/elyreberin/elyreberin-resources-03) · ★0 · — — 媽媽陪兒子高考短劇免費線上播放 - 天短劇庫_獨家高能沉浸式AI短劇 |
451. [elyreberin/elyreberin-resources-04](https://github.com/elyreberin/elyreberin-resources-04) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
452. [elyreberin/elyreberin-resources-06](https://github.com/elyreberin/elyreberin-resources-06) · ★0 · — — 媽媽陪兒子高考短劇免費線上播放 - 天短劇庫_獨家高能沉浸式AI短劇 |
453. [elyreberin/elyreberin-resources-08](https://github.com/elyreberin/elyreberin-resources-08) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
454. [Emila-FRC/word-crush](https://github.com/Emila-FRC/word-crush) · ★0 · — — 高考英语 3500 词消消乐
455. [enags9104-sudo/gaoshu-derivative-notes](https://github.com/enags9104-sudo/gaoshu-derivative-notes) · ★0 · HTML — Interactive calculus paper: analyzing Gaokao derivative problems from First-Year Calculus
456. [End-0109/gaokao-sim](https://github.com/End-0109/gaokao-sim) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
457. [eptonx/gaokao_volunteer](https://github.com/eptonx/gaokao_volunteer) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
458. [esonlite/gaokao](https://github.com/esonlite/gaokao) · ★0 · TypeScript — gaokao
459. [Ethan-Kent/gaokaogedan](https://github.com/Ethan-Kent/gaokaogedan) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
460. [EthanHuangEbor/hubei-gaokao-advisor](https://github.com/EthanHuangEbor/hubei-gaokao-advisor) · ★0 · Python — Hubei Gaokao volunteer recommendation MVP
461. [ethanl-dev/english-gaokao-test-creator](https://github.com/ethanl-dev/english-gaokao-test-creator) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
462. [eyeyeyye/eyeyeyye-word-orbit-gaokao](https://github.com/eyeyeyye/eyeyeyye-word-orbit-gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
463. [Faier/gaokao-chem](https://github.com/Faier/gaokao-chem) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
464. [fan015526/gaokao-japanese](https://github.com/fan015526/gaokao-japanese) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
465. [fangge/gaokaoscore](https://github.com/fangge/gaokaoscore) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
466. [farfun/utools-gaokao-score](https://github.com/farfun/utools-gaokao-score) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
467. [Feiflydog/College](https://github.com/Feiflydog/College) · ★0 · — — 爬取高考派大学排名
468. [feist201-openloong/gaokao-zhitian](https://github.com/feist201-openloong/gaokao-zhitian) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
469. [feixue98/gaokao-words](https://github.com/feixue98/gaokao-words) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
470. [feller2021/gaokao](https://github.com/feller2021/gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
471. [fengxiao334455/gaokao-political-cards](https://github.com/fengxiao334455/gaokao-political-cards) · ★0 · HTML — 高考政治知识卡片
472. [fengxiao334455/history-gaokao-review](https://github.com/fengxiao334455/history-gaokao-review) · ★0 · JavaScript — Beijing Gaokao History Review
473. [fengxiao334455/word-remember-static](https://github.com/fengxiao334455/word-remember-static) · ★0 · JavaScript — Beijing Gaokao English Word Review
474. [fish3178888/fujian-gaokao-volunteer](https://github.com/fish3178888/fujian-gaokao-volunteer) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
475. [fishwhite2025/pilot-recruit-2027](https://github.com/fishwhite2025/pilot-recruit-2027) · ★0 · HTML — 2027 年高考民航招飞简章与分省初检安排交互式指南（耳音老师）
476. [fjsfry/gaokao](https://github.com/fjsfry/gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
477. [Flians/GaokaoHelper](https://github.com/Flians/GaokaoHelper) · ★0 · PHP — yii
478. [FLingChen/gaokao](https://github.com/FLingChen/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
479. [FLingChen/Gaokao_volunteer](https://github.com/FLingChen/Gaokao_volunteer) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
480. [flyingbluegithub/guangdong-subject-explorer](https://github.com/flyingbluegithub/guangdong-subject-explorer) · ★0 · HTML — 广东2027入学与2030高考选科探索MVP：兴趣、学习证据、专业样本与12组合对比
481. [folgercn/guizhou-gaokao-data](https://github.com/folgercn/guizhou-gaokao-data) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
482. [foreverlasting1202/gaokao](https://github.com/foreverlasting1202/gaokao) · ★0 · TeX — （作者未填写描述；仓库名指向高考主题，主要语言：TeX）
483. [Frame-lix/make-effort-for-gaokao](https://github.com/Frame-lix/make-effort-for-gaokao) · ★0 · Python — 关于中国网友谈起高考就出现固定话术这件事，我研究出了一套底层代码
484. [franksong2702/gaokao-wiki](https://github.com/franksong2702/gaokao-wiki) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
485. [ftyvivi/gaokao-volunteer-advisor](https://github.com/ftyvivi/gaokao-volunteer-advisor) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
486. [Fu314-yi/cq-gaokao-mvp](https://github.com/Fu314-yi/cq-gaokao-mvp) · ★0 · EJS — （作者未填写描述；仓库名指向高考主题，主要语言：EJS）
487. [fubinyan/gaokao19-lean-juan1](https://github.com/fubinyan/gaokao19-lean-juan1) · ★0 · Lean — formulization about 2026 gaokao shuxue juan1, question 19
488. [fukfuk9-cmd/marathon-gaokao](https://github.com/fukfuk9-cmd/marathon-gaokao) · ★0 · HTML — Marathon 高考
489. [fukfuk9-cmd/marathon-gaokao2](https://github.com/fukfuk9-cmd/marathon-gaokao2) · ★0 · HTML — Marathon 高考
490. [fukfuk9-cmd/marathon-gaokao3](https://github.com/fukfuk9-cmd/marathon-gaokao3) · ★0 · HTML — Marathon 高考
491. [fukfuk9-cmd/marathon-gaokao4](https://github.com/fukfuk9-cmd/marathon-gaokao4) · ★0 · HTML — Marathon 高考
492. [fyq0248/gaokao-recommend-flow](https://github.com/fyq0248/gaokao-recommend-flow) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
493. [G1rRr/Career-Life-Survival](https://github.com/G1rRr/Career-Life-Survival) · ★0 · HTML — 职业人生模拟器 - 从高考到退休的完整职业人生体验。单文件HTML，纯白蓝粉配色，响应式设计。
494. [gaofanrui/xingaokao](https://github.com/gaofanrui/xingaokao) · ★0 · — — 新高考项目小组仓库
495. [gaofred/gaokao-b-passage-finder](https://github.com/gaofred/gaokao-b-passage-finder) · ★0 · Python — 为高考英语阅读 B 篇找语篇：先判体裁谱系（A1/A2 叙事为靶心，D 谱系一票否决），再过结构预检（空弧/引语/升华/时间线）
496. [gaofred/gaokao-cd-article-finder](https://github.com/gaofred/gaokao-cd-article-finder) · ★0 · Python — 为高考英语阅读 C/D 篇找外刊：学术说明文与思辨议论文，要求有论证骨架、能压到 320–350 词
497. [gaohl3/gaokao-volunteer](https://github.com/gaohl3/gaokao-volunteer) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
498. [gaokao141/gaokao-english](https://github.com/gaokao141/gaokao-english) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
499. [gaokao680/gaokao680](https://github.com/gaokao680/gaokao680) · ★0 · — — Config files for my GitHub profile.
500. [gaokaohelper/gaokao](https://github.com/gaokaohelper/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
501. [gaokaolevel3iptopscorer/gaokaolevel3iptopscorer](https://github.com/gaokaolevel3iptopscorer/gaokaolevel3iptopscorer) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
502. [gaokaolevel3iptopscorer/gaokaolevel3iptopscorer.github.io](https://github.com/gaokaolevel3iptopscorer/gaokaolevel3iptopscorer.github.io) · ★0 · CSS — （作者未填写描述；仓库名指向高考主题，主要语言：CSS）
503. [gaotianhang/gaokao](https://github.com/gaotianhang/gaokao) · ★0 · Vue — 毕设
504. [gaoyingxie/cloud-baby](https://github.com/gaoyingxie/cloud-baby) · ★0 · JavaScript — 云养娃 - 从出生到高考的养成游戏
505. [Gary-builds/gaokao](https://github.com/Gary-builds/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
506. [garywang1982-tech/gaokao-cloze](https://github.com/garywang1982-tech/gaokao-cloze) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
507. [garywang1982-tech/gaokao-section](https://github.com/garywang1982-tech/gaokao-section) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
508. [Gaskell-1206/2026gaokao](https://github.com/Gaskell-1206/2026gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
509. [Gaskell-1206/gaokao-volunteer-tool](https://github.com/Gaskell-1206/gaokao-volunteer-tool) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
510. [gcfeng574/gaokaoAI](https://github.com/gcfeng574/gaokaoAI) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
511. [gdshjzm/QZDH_Gaokao-data](https://github.com/gdshjzm/QZDH_Gaokao-data) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
512. [gebeiishandsome-a11y/Gaokao-voc](https://github.com/gebeiishandsome-a11y/Gaokao-voc) · ★0 · Python — Helping Chinese High School Students Learning English.
513. [gelun/GaoKaoBaoKao](https://github.com/gelun/GaoKaoBaoKao) · ★0 · — — gaokao2015
514. [gfatzd/gaokao-math](https://github.com/gfatzd/gaokao-math) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
515. [Girrraffe/gaokao-tool](https://github.com/Girrraffe/gaokao-tool) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
516. [giulia1901/Data_Analytics_final_project](https://github.com/giulia1901/Data_Analytics_final_project) · ★0 · R — gaokao-985-analysis
517. [GoodeSam/gaokao-vocabulary-size-test](https://github.com/GoodeSam/gaokao-vocabulary-size-test) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
518. [goodniuniu/gaokao-english-vocab](https://github.com/goodniuniu/gaokao-english-vocab) · ★0 · JavaScript — gaokao-english-vocab
519. [goodniuniu/gaokao-math-practice](https://github.com/goodniuniu/gaokao-math-practice) · ★0 · HTML — gaokao-math-practice
520. [grapeuncle/gaokao](https://github.com/grapeuncle/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
521. [guanlanshuobo/guanlan-workstation](https://github.com/guanlanshuobo/guanlan-workstation) · ★0 · HTML — 观澜硕博工作台 — 高考规划 / 保研 / 考研 / 申博全场景业务管理（单 HTML 文件）
522. [gzgky/gaokao-major](https://github.com/gzgky/gaokao-major) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
523. [GZY123456/gaokao-major-match](https://github.com/GZY123456/gaokao-major-match) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
524. [HackSing/gaokao-volunteer-research](https://github.com/HackSing/gaokao-volunteer-research) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
525. [haha1903/changhai.me](https://github.com/haha1903/changhai.me) · ★0 · JavaScript — Interactive knowledge graph for Shanghai gaokao (physics/electromagnetism, more coming)
526. [haileishui/pageProcessor-project](https://github.com/haileishui/pageProcessor-project) · ★0 · Java — gaokao
527. [hajimi-Ovo/gd-gaokao-volunteer](https://github.com/hajimi-Ovo/gd-gaokao-volunteer) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
528. [Hajimide91/gaokao-recommend](https://github.com/Hajimide91/gaokao-recommend) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
529. [halfoffive/gaokao-moxie-chuangguan-helper](https://github.com/halfoffive/gaokao-moxie-chuangguan-helper) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
530. [Han0HanZero/hebeiCEEFileSubmissionSimulation](https://github.com/Han0HanZero/hebeiCEEFileSubmissionSimulation) · ★0 · Python — 完全由豆包编写的河北高考模拟投档程序。
531. [hanline814-crypto/my-gaokao-tiku](https://github.com/hanline814-crypto/my-gaokao-tiku) · ★0 · — — my-gaokao-tiku
532. [hanlintao/gaokaosentences](https://github.com/hanlintao/gaokaosentences) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
533. [haohuoer/haohuoer.github.io](https://github.com/haohuoer/haohuoer.github.io) · ★0 · CSS — 高考应援博客 定向至gaokao2021.club
534. [haopengbo6-maker/e-flower-gaokao-](https://github.com/haopengbo6-maker/e-flower-gaokao-) · ★0 · — — 给复读的同学做了一个电子樱花，音乐播放界面
535. [haoshuai666/gaokaotest](https://github.com/haoshuai666/gaokaotest) · ★0 · Vue — gaokao_product
536. [HapSoul/gaokao-simulator](https://github.com/HapSoul/gaokao-simulator) · ★0 · TypeScript — 高考模拟器文字游戏
537. [HapSoul/gaokao-vercel](https://github.com/HapSoul/gaokao-vercel) · ★0 · — — 高考模拟器 Vercel 部署
538. [harry-bytefina/shihuan-study](https://github.com/harry-bytefina/shihuan-study) · ★0 · HTML — 十环 · 天津高考英语学习站试用版
539. [hasdasdsdf/lean-gaokao](https://github.com/hasdasdsdf/lean-gaokao) · ★0 · Lean — （作者未填写描述；仓库名指向高考主题，主要语言：Lean）
540. [hcd83914-design/gaokao-volunteer-query](https://github.com/hcd83914-design/gaokao-volunteer-query) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
541. [hebolei/2019GAOKAO](https://github.com/hebolei/2019GAOKAO) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
542. [helenZhung/gaokao-study-hub](https://github.com/helenZhung/gaokao-study-hub) · ★0 · HTML — 数学、地理、语文三科闯关总站（北京高考）· 无需统一账户
543. [hellger/yn-gkcx-2018](https://github.com/hellger/yn-gkcx-2018) · ★0 · Python — 云南高考成绩批量查询，
544. [henrw/GaoKaoEnglishEssayGrading](https://github.com/henrw/GaoKaoEnglishEssayGrading) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
545. [HeritageOfficial/NNUSES-Gaokao-Wiki](https://github.com/HeritageOfficial/NNUSES-Gaokao-Wiki) · ★0 · — — A Gaokao Wiki built in NNUSES, for public
546. [hermesdigitalbr-spec/gaokao3-legal](https://github.com/hermesdigitalbr-spec/gaokao3-legal) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
547. [heyigru0118/Gaokaoshuxue](https://github.com/heyigru0118/Gaokaoshuxue) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
548. [Hhaha233/NCEE-gaokao-2026-score-rank-fitter](https://github.com/Hhaha233/NCEE-gaokao-2026-score-rank-fitter) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
549. [hhhhamburger/gaokao_volunteer](https://github.com/hhhhamburger/gaokao_volunteer) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
550. [HiBert-He/gaokao-guide](https://github.com/HiBert-He/gaokao-guide) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
551. [historychenkai/gaokao-history-graph](https://github.com/historychenkai/gaokao-history-graph) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
552. [HittyGubby/gkdat](https://github.com/HittyGubby/gkdat) · ★0 · Svelte — Gaokao cross-province data visualizer
553. [hljymnl/gaokao-arts-chongci](https://github.com/hljymnl/gaokao-arts-chongci) · ★0 · HTML — 🎯 艺考冲刺营 · 文科历史 · 长笛生专属（2027高考冲刺）
554. [hlt292180-sketch/gaokao-volunteer](https://github.com/hlt292180-sketch/gaokao-volunteer) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
555. [hoey94/flask-gaokao](https://github.com/hoey94/flask-gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
556. [Hofe666/gaokao-helper](https://github.com/Hofe666/gaokao-helper) · ★0 · HTML — gaokao-helper
557. [HorineO/gaokao-summery](https://github.com/HorineO/gaokao-summery) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
558. [hpfhpf1013/gaokao](https://github.com/hpfhpf1013/gaokao) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
559. [hs2500000/gaokao](https://github.com/hs2500000/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
560. [hs2500000/gaokao-cheer](https://github.com/hs2500000/gaokao-cheer) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
561. [hslx3y3h/gaokaotiku](https://github.com/hslx3y3h/gaokaotiku) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
562. [HsuanZhao/LawyerSimulatorGame](https://github.com/HsuanZhao/LawyerSimulatorGame) · ★0 · HTML — 一款基于浏览器运行的文字模拟游戏，以黑色幽默的方式演绎一名法律人从出生到“退休”的完整职业生涯。你将在开局分配属性、选择词缀，经历高考、司考、红圈所实习、加班、刑事辩护等真实（且荒诞）的人生节点，最终走向各种啼笑皆非的结局。
563. [huangfeifei05/gaokao-wishes](https://github.com/huangfeifei05/gaokao-wishes) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
564. [huanggq165/huanggq165.github.io](https://github.com/huanggq165/huanggq165.github.io) · ★0 · HTML — 个人主页 + 站长验证文件 + 2026雨中高考数据入口
565. [huanglth/PokeScore](https://github.com/huanglth/PokeScore) · ★0 · JavaScript — From Gaokao To Pokemon
566. [huangmei-minming/statistical-fairness-gaokao-scaling-simulation](https://github.com/huangmei-minming/statistical-fairness-gaokao-scaling-simulation) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
567. [Huangxuejing/xingaokao](https://github.com/Huangxuejing/xingaokao) · ★0 · — — 新高考
568. [huanmsf/gaokaofill](https://github.com/huanmsf/gaokaofill) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
569. [Huaxiyao/blind-gaokao-score](https://github.com/Huaxiyao/blind-gaokao-score) · ★0 · HTML — 盲选高考成绩 — 纯 HTML 单文件四科盲选互动小游戏（Blind-Pick Gaokao Score Mini Game）
570. [huaz2051391/gaokao-heart](https://github.com/huaz2051391/gaokao-heart) · ★0 · HTML — 高考祝福
571. [HubertYHZhang/gaokao](https://github.com/HubertYHZhang/gaokao) · ★0 · Jupyter Notebook — （作者未填写描述；仓库名指向高考主题，主要语言：Jupyter Notebook）
572. [huizaikk/gaokao](https://github.com/huizaikk/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
573. [husenzheng2026-create/gaokao-major-planning](https://github.com/husenzheng2026-create/gaokao-major-planning) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
574. [HUXIYANG202608/HUXIYANG202608-b1u1-word-game-gaokao](https://github.com/HUXIYANG202608/HUXIYANG202608-b1u1-word-game-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
575. [HUXIYANG202608/HUXIYANG202608-b1u2-word-game-gaokao](https://github.com/HUXIYANG202608/HUXIYANG202608-b1u2-word-game-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
576. [HUXIYANG202608/HUXIYANG202608-b1u3-word-game-gaokao](https://github.com/HUXIYANG202608/HUXIYANG202608-b1u3-word-game-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
577. [HUXIYANG202608/HUXIYANG202608-b1u4-word-game-gaokao](https://github.com/HUXIYANG202608/HUXIYANG202608-b1u4-word-game-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
578. [HUXIYANG202608/HUXIYANG202608-b1u5-word-game-gaokao](https://github.com/HUXIYANG202608/HUXIYANG202608-b1u5-word-game-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
579. [HUXIYANG202608/HUXIYANG202608-b1u6-word-game-gaokao](https://github.com/HUXIYANG202608/HUXIYANG202608-b1u6-word-game-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
580. [HUXIYANG202608/HUXIYANG202608-b2u1-word-game-gaokao](https://github.com/HUXIYANG202608/HUXIYANG202608-b2u1-word-game-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
581. [HUXIYANG202608/HUXIYANG202608-b3u2-word-game-gaokao](https://github.com/HUXIYANG202608/HUXIYANG202608-b3u2-word-game-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
582. [HUXIYANG202608/HUXIYANG202608-irregular-verbs-gaokao](https://github.com/HUXIYANG202608/HUXIYANG202608-irregular-verbs-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
583. [hxqnbcnm66/gaokao-resources](https://github.com/hxqnbcnm66/gaokao-resources) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
584. [Hydrcat/cat-breed-gaokao](https://github.com/Hydrcat/cat-breed-gaokao) · ★0 · JavaScript — 猫咪品种检验全国高考：非官方娱乐小测，静态页面。
585. [Hydrcat/mecha-fan-gaokao](https://github.com/Hydrcat/mecha-fan-gaokao) · ★0 · JavaScript — 机甲题材骨灰级粉丝判定全国高考：非官方娱乐小测，静态页面。
586. [Hypersomnia20/gaokao-magic](https://github.com/Hypersomnia20/gaokao-magic) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
587. [hz1913323442-source/Gaokaolu](https://github.com/hz1913323442-source/Gaokaolu) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
588. [hzz-1123/gaokao-jiayou](https://github.com/hzz-1123/gaokao-jiayou) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
589. [IAdversityI/EduProject](https://github.com/IAdversityI/EduProject) · ★0 · JavaScript — A demo about gaokao,university,project
590. [icanai/gaokaoguide](https://github.com/icanai/gaokaoguide) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
591. [icelikey/gaokao-xinsheng](https://github.com/icelikey/gaokao-xinsheng) · ★0 · TypeScript — Gaokao Xinsheng cloud-first MVP
592. [icelikey/gaokao-xinsheng1](https://github.com/icelikey/gaokao-xinsheng1) · ★0 · — — Gaokao Xinsheng cloud-first MVP
593. [iddingszhz/gaokao](https://github.com/iddingszhz/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
594. [ieduer/gaokao](https://github.com/ieduer/gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
595. [igweek/gaokao-english](https://github.com/igweek/gaokao-english) · ★0 · TypeScript — 高考英语、分类背诵
596. [iio2m/gaokao-guangxi](https://github.com/iio2m/gaokao-guangxi) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
597. [Ikki6666/zhejiang_gaokao](https://github.com/Ikki6666/zhejiang_gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
598. [ikugast/gaokaotest](https://github.com/ikugast/gaokaotest) · ★0 · TypeScript — gaokao test
599. [illudew/air](https://github.com/illudew/air) · ★0 · HTML — 高考特辑
600. [iMikeLiu/Project](https://github.com/iMikeLiu/Project) · ★0 · JavaScript — 高考
601. [IngeTeng/souxiaotong](https://github.com/IngeTeng/souxiaotong) · ★0 · PHP — 高考分数和学校匹配查询公众号
602. [INGg/gaokao_yuce](https://github.com/INGg/gaokao_yuce) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
603. [iris0000/gaokao](https://github.com/iris0000/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
604. [JaAlex09/gaokao-question-bank](https://github.com/JaAlex09/gaokao-question-bank) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
605. [JackPeng-Coder/gaokao-analysis-gd](https://github.com/JackPeng-Coder/gaokao-analysis-gd) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
606. [jadon7/gaokao-life-simulator](https://github.com/jadon7/gaokao-life-simulator) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
607. [jamesbong10/gaokao-analysis](https://github.com/jamesbong10/gaokao-analysis) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
608. [jayjaychan0124-bit/butainsunny](https://github.com/jayjaychan0124-bit/butainsunny) · ★0 · HTML — butian阳光高考漏洞示范
609. [JeffDing/gaokao-essay-writer](https://github.com/JeffDing/gaokao-essay-writer) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
610. [Jendeubang/Gaokao_agent](https://github.com/Jendeubang/Gaokao_agent) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
611. [JHgit2026/gaokao2026](https://github.com/JHgit2026/gaokao2026) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
612. [jhl-Det/Tencent-Yuanbao-Gaokao](https://github.com/jhl-Det/Tencent-Yuanbao-Gaokao) · ★0 · Python — 用于腾讯元宝的高考skill
613. [jhw258790/gk-score-analysis](https://github.com/jhw258790/gk-score-analysis) · ★0 · HTML — Inner Mongolia Gaokao score-percentile analysis (2022-2025): 4375 real records, MySQL + window functions + Flask/ECharts.
614. [jiabonan/GaoKao](https://github.com/jiabonan/GaoKao) · ★0 · — — no descriptions
615. [jialu-Fang/gaokao-blessing](https://github.com/jialu-Fang/gaokao-blessing) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
616. [Jiangbowen0630/hlj-gaokao-advisor-download](https://github.com/Jiangbowen0630/hlj-gaokao-advisor-download) · ★0 · HTML — ??????????? 2026 ??????
617. [Jiangsansui/2019.5.17gaokao](https://github.com/Jiangsansui/2019.5.17gaokao) · ★0 · Vue — work
618. [jiekewen/volunteer](https://github.com/jiekewen/volunteer) · ★0 · JavaScript — gaokao-volunteer
619. [jieMaryeij-JIE/gaokao-helper](https://github.com/jieMaryeij-JIE/gaokao-helper) · ★0 · Python — 每日提醒上传卷子，自动分析卷子内容和错题，生成高中生可以听懂的错题讲解。有错题本功能，可以记录错题，每周可以生成分析报告。
620. [jim1338/SeniorHighSchoolLessonsArrangement](https://github.com/jim1338/SeniorHighSchoolLessonsArrangement) · ★0 · Java — 新高考课表安排器
621. [jimexifeng/gaokao-workbench](https://github.com/jimexifeng/gaokao-workbench) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
622. [JinchiHan-LOL/gaokao](https://github.com/JinchiHan-LOL/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
623. [JingBh/zgk-avatar](https://github.com/JingBh/zgk-avatar) · ★0 · Vue — 清华附中中高考加油头像生成器
624. [jingchunYuan/YJR_gaokaoquan](https://github.com/jingchunYuan/YJR_gaokaoquan) · ★0 · Objective-C — gaokaoquan 代码
625. [jingh1985-png/gaokao-test-stack](https://github.com/jingh1985-png/gaokao-test-stack) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
626. [jinglf000/gaokao-major-report](https://github.com/jinglf000/gaokao-major-report) · ★0 · HTML — 高考热门专业调研报告 - 11个专业的课程、排名与就业 (Courses, Rankings & Employment for 11 Gaokao Majors)
627. [jinnian8848/gkcp](https://github.com/jinnian8848/gkcp) · ★0 · HTML — 高考生港澳留学测评
628. [jman92893-wq/guoguo-gaokao1](https://github.com/jman92893-wq/guoguo-gaokao1) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
629. [jmexe/GKPredict](https://github.com/jmexe/GKPredict) · ★0 · Python — A prediction model for Chinese Gaokao
630. [joanna2joanna/gaokao-2026](https://github.com/joanna2joanna/gaokao-2026) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
631. [jobbofhe/Gaokao](https://github.com/jobbofhe/Gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
632. [JQ3286/gaokao-sequence-memory](https://github.com/JQ3286/gaokao-sequence-memory) · ★0 · HTML — 2023全国乙卷等差数列与绝对值数列四芯片记忆训练
633. [jqr2008/gaokao-assistant](https://github.com/jqr2008/gaokao-assistant) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
634. [jsjtsty/DynamicPassword](https://github.com/jsjtsty/DynamicPassword) · ★0 · C++ — A simple tool to manager Dynamic Password in Gaokao.
635. [jterroblate/gk3500-pages-qa](https://github.com/jterroblate/gk3500-pages-qa) · ★0 · HTML — Temporary GitHub Pages QA package for Gaokao 3500 review system
636. [jumby77/gaokao-vocab-game](https://github.com/jumby77/gaokao-vocab-game) · ★0 · HTML — ??????????
637. [Juneteazuo/gaokao-quiz](https://github.com/Juneteazuo/gaokao-quiz) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
638. [Junyu-Jiang0508/GAOKAO](https://github.com/Junyu-Jiang0508/GAOKAO) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
639. [justForLu/gaokao](https://github.com/justForLu/gaokao) · ★0 · PHP — （作者未填写描述；仓库名指向高考主题，主要语言：PHP）
640. [jz508/gaokao-bukao](https://github.com/jz508/gaokao-bukao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
641. [k1ryulong6-source/Filp-gaokao](https://github.com/k1ryulong6-source/Filp-gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
642. [K3tty5555/AI_gaokao](https://github.com/K3tty5555/AI_gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
643. [kabasky1/gaokao-volunteer](https://github.com/kabasky1/gaokao-volunteer) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
644. [Kacau19/gaokao-2026](https://github.com/Kacau19/gaokao-2026) · ★0 · TeX — （作者未填写描述；仓库名指向高考主题，主要语言：TeX）
645. [kaiking01/test-xx01](https://github.com/kaiking01/test-xx01) · ★0 · HTML — 一个关于高考策略的静态页面临时部署
646. [kanggaofeng/gaokao](https://github.com/kanggaofeng/gaokao) · ★0 · Vue — 高考项目
647. [karlZhao9/gaokao](https://github.com/karlZhao9/gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
648. [keeper527/gaokao-drill-site](https://github.com/keeper527/gaokao-drill-site) · ★0 · JavaScript — 一次性演练仓：publish_pages 真实面首跑（跑完即弃）
649. [kehaofeng/fujian-gaokao-assistant](https://github.com/kehaofeng/fujian-gaokao-assistant) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
650. [kerrrr-85/gaokao-math-lab](https://github.com/kerrrr-85/gaokao-math-lab) · ★0 · JavaScript — 函数与导数·高考数学交互式学习台（课标骨架+方法卡+间隔重复+错题本+知识图谱）
651. [Kexin93/Gaokao](https://github.com/Kexin93/Gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
652. [KF007kf/-](https://github.com/KF007kf/-) · ★0 · HTML — 一起来参加牛油高考吧！
653. [khanzhang/gaokao-tool](https://github.com/khanzhang/gaokao-tool) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
654. [kidswonder/hello-world0608](https://github.com/kidswonder/hello-world0608) · ★0 · — — 今天是高考的日子
655. [Kira0220-eng/gaokao-volunteer-tool](https://github.com/Kira0220-eng/gaokao-volunteer-tool) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
656. [Kiritodxy/PiliPlus-jxstudy](https://github.com/Kiritodxy/PiliPlus-jxstudy) · ★0 · Dart — PiliPlus 江西学习守护版 —— 面向江西新高考(3+1+2)物化生选科的 B 站第三方客户端定制版，内置 621 条学习白名单关键词
657. [konglx90/gaokao](https://github.com/konglx90/gaokao) · ★0 · JavaScript — A china map demo of highcharts.
658. [kris1141/gaokao](https://github.com/kris1141/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
659. [kris1141/gaokao-preview-previous](https://github.com/kris1141/gaokao-preview-previous) · ★0 · HTML — 这个项目的预览版（previous版）
660. [Kstrio/gkbs](https://github.com/Kstrio/gkbs) · ★0 · JavaScript — 陕西高考背诵站
661. [KuzuryuYaichi-0721/gaokao-question-bank-full](https://github.com/KuzuryuYaichi-0721/gaokao-question-bank-full) · ★0 · — — Public full GaokaoCoach question bank: 6,265 questions, CC BY 4.0.
662. [lambGirl/umigame](https://github.com/lambGirl/umigame) · ★0 · JavaScript — umi 做的高考小游戏
663. [LanPeiYi/-](https://github.com/LanPeiYi/-) · ★0 · — — 爬取
664. [lanpinggai666/gaokao](https://github.com/lanpinggai666/gaokao) · ★0 · C# — （作者未填写描述；仓库名指向高考主题，主要语言：C#）
665. [laolianzi-reading/yuwen](https://github.com/laolianzi-reading/yuwen) · ★0 · HTML — 2025新高考I卷语文阅读训练
666. [laotanAndzijun/qipa](https://github.com/laotanAndzijun/qipa) · ★0 · JavaScript — 奇葩高考游戏
667. [lasuke-99/gaokao](https://github.com/lasuke-99/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
668. [Laurus-L/gaokao-advisor](https://github.com/Laurus-L/gaokao-advisor) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
669. [Lazlofo/gaokaoGrades](https://github.com/Lazlofo/gaokaoGrades) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
670. [lcc806/lxj2](https://github.com/lcc806/lxj2) · ★0 · HTML — 恭喜你高考562分加油
671. [leapeng/gaokao-volunteer-assistant](https://github.com/leapeng/gaokao-volunteer-assistant) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
672. [lei553943-cmd/gaokao-simulator](https://github.com/lei553943-cmd/gaokao-simulator) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
673. [LeiSuCN/Gaokaochaxun](https://github.com/LeiSuCN/Gaokaochaxun) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
674. [lemon150637/gaokao-sd-2025](https://github.com/lemon150637/gaokao-sd-2025) · ★0 · HTML — 2025山东高考省内可报专业完整表
675. [lemonyyye/gaokao](https://github.com/lemonyyye/gaokao) · ★0 · — — 学弟学妹们，高考加油！
676. [LeonMa199401/cui-hongwei](https://github.com/LeonMa199401/cui-hongwei) · ★0 · — — 中篇小说《我的同学崔洪伟》—— 每日 09:00 更新一章（7 章 · 约 1.4 万字）
677. [lfjhcd/gaokao-essay-grader](https://github.com/lfjhcd/gaokao-essay-grader) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
678. [Lhs99061250630/xgk](https://github.com/Lhs99061250630/xgk) · ★0 · — — 这是新高考平台的库
679. [lhy20070526-byte/https-gaokao-study-plan-trial.wenkaili1980.chatgpt.site](https://github.com/lhy20070526-byte/https-gaokao-study-plan-trial.wenkaili1980.chatgpt.site) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
680. [liangjiahewinnie/math2009](https://github.com/liangjiahewinnie/math2009) · ★0 · — — 2009年全国高考数学
681. [liangjiahewinnie/math2010](https://github.com/liangjiahewinnie/math2010) · ★0 · — — 2010年全国高考数学
682. [liangjiahewinnie/math2011](https://github.com/liangjiahewinnie/math2011) · ★0 · — — 2011年全国高考数学
683. [liangjiahewinnie/math2012](https://github.com/liangjiahewinnie/math2012) · ★0 · — — 2012年全国高考数学
684. [liangjiahewinnie/math2013](https://github.com/liangjiahewinnie/math2013) · ★0 · — — 2013年全国高考数学 2013年河南中考数学
685. [liangjiahewinnie/math2014](https://github.com/liangjiahewinnie/math2014) · ★0 · — — 2014年全国高考数学 2014年河南中考数学
686. [liangjiahewinnie/math2015](https://github.com/liangjiahewinnie/math2015) · ★0 · — — 2015年全国高考数学
687. [liangjiahewinnie/math2016](https://github.com/liangjiahewinnie/math2016) · ★0 · — — 2016年全国高考数学 2016年河南中考数学
688. [liangjiahewinnie/math2017](https://github.com/liangjiahewinnie/math2017) · ★0 · — — 2017年全国高考数学 2017年河南中考数学
689. [liangjiahewinnie/math2018](https://github.com/liangjiahewinnie/math2018) · ★0 · — — 2018年全国高考数学 2018年河南中考数学
690. [liangjiaxin1994-blip/gaokao](https://github.com/liangjiaxin1994-blip/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
691. [liansing/dingchao](https://github.com/liansing/dingchao) · ★0 · — — 智教研究——丁超中高考分享
692. [licong-git-dev/gaokao-report](https://github.com/licong-git-dev/gaokao-report) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
693. [lightweighthgj-pixel/gaokao](https://github.com/lightweighthgj-pixel/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
694. [Lii-pear/gaokao-analysis-system](https://github.com/Lii-pear/gaokao-analysis-system) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
695. [LiJiGuangX/LiJiGuangX.github.io](https://github.com/LiJiGuangX/LiJiGuangX.github.io) · ★0 · HTML — 后浪高考展示页
696. [likeapangder/gaokao2026](https://github.com/likeapangder/gaokao2026) · ★0 · JavaScript — gaokao prototype
697. [Linear27/guangxi-gaokao-2026](https://github.com/Linear27/guangxi-gaokao-2026) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
698. [linlinzzo/gaokao-2022](https://github.com/linlinzzo/gaokao-2022) · ★0 · — — 你的高考，又怎样呢？
699. [LinXin-111/gaokao-advisor](https://github.com/LinXin-111/gaokao-advisor) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
700. [Linyuan-ddd/gaokao-assistant](https://github.com/Linyuan-ddd/gaokao-assistant) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
701. [linzihe/gaokao](https://github.com/linzihe/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
702. [linzuohong/gaokao-college](https://github.com/linzuohong/gaokao-college) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
703. [linzuohong/gaokao-volunteer](https://github.com/linzuohong/gaokao-volunteer) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
704. [linzuohong2026-cell/gaokao-physics-video-reference](https://github.com/linzuohong2026-cell/gaokao-physics-video-reference) · ★0 · — — 高考物理视频参考
705. [lions691009/architect-regulations-quiz-114-115](https://github.com/lions691009/architect-regulations-quiz-114-115) · ★0 · HTML — 建築師高考營建法規與實務 114、115 年歷屆測驗與考選部 PDF
706. [lishanyuan12/gaokao-volunteer-site](https://github.com/lishanyuan12/gaokao-volunteer-site) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
707. [lishiming20270511/GaoKaoAi](https://github.com/lishiming20270511/GaoKaoAi) · ★0 · — — gaokao
708. [litaojin/wenyan-study](https://github.com/litaojin/wenyan-study) · ★0 · HTML — 文言研习：从课内精读到高考阅读
709. [LitzGymrat/2026-heartfelt-messages-before-gaokao](https://github.com/LitzGymrat/2026-heartfelt-messages-before-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
710. [liubo110077/gaokao-english](https://github.com/liubo110077/gaokao-english) · ★0 · HTML — 2023高考英语甲卷B篇精读
711. [liuearthonline/gaokao-cheer-site](https://github.com/liuearthonline/gaokao-cheer-site) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
712. [liuliuliu12445/legend-sf-guide-9293lleg](https://github.com/liuliuliu12445/legend-sf-guide-9293lleg) · ★0 · — — 2026新开高考英语答题技巧攻略（高考英语答题技巧攻略视频）与高爆率通关攻略中心。
713. [liuyaoli12345/gaokao_backend](https://github.com/liuyaoli12345/gaokao_backend) · ★0 · CSS — （作者未填写描述；仓库名指向高考主题，主要语言：CSS）
714. [liuzhuoling2011/gaokao-hukou-query](https://github.com/liuzhuoling2011/gaokao-hukou-query) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
715. [livia531707-netizen/115-](https://github.com/livia531707-netizen/115-) · ★0 · TypeScript — 115高考三級求職適配測驗
716. [lixworth/2022gaokao](https://github.com/lixworth/2022gaokao) · ★0 · HTML — 这是一个黑历史 不要看！！
717. [lizhengting/GaoKao](https://github.com/lizhengting/GaoKao) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
718. [lizhuolun2010/gaokao-physics](https://github.com/lizhuolun2010/gaokao-physics) · ★0 · Python — GitHub Pages distribution for Physics Motion Lab
719. [ljlruaruarua/bimao-essay-materials](https://github.com/ljlruaruarua/bimao-essay-materials) · ★0 · — — 高考议论文素材库：按 12 个立意方向整理的素材索引（含可论证角度与常见误区）· 166 篇素材
720. [llluuueee/lilygo-t-display-s3-projects](https://github.com/llluuueee/lilygo-t-display-s3-projects) · ★0 · C++ — 高考假无聊产物，大大大西瓜，可惜她不在了，贪吃蛇还有valefor，2048.无聊，无吊
721. [lllzzzkkk-max/gaokao-blessing](https://github.com/lllzzzkkk-max/gaokao-blessing) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
722. [lm271199lmp/gaokao-advice](https://github.com/lm271199lmp/gaokao-advice) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
723. [lm271199lmp/gaokaothing](https://github.com/lm271199lmp/gaokaothing) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
724. [lnmobile2026/hermes-](https://github.com/lnmobile2026/hermes-) · ★0 · — — hermes高考数学库
725. [lnzhanghao/gaokao](https://github.com/lnzhanghao/gaokao) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
726. [loader3229/gaokaotree](https://github.com/loader3229/gaokaotree) · ★0 · JavaScript — The Gaokao Tree by qq1010903229
727. [Lomankking/gaokao-2028](https://github.com/Lomankking/gaokao-2028) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
728. [longlon651/RivotriL](https://github.com/longlon651/RivotriL) · ★0 · — — 真相資訊,快被遺忘的歷史,後代子孫高考必備
729. [longshu715/gaokao-query](https://github.com/longshu715/gaokao-query) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
730. [longyou-xsl/gaokao-volunteer](https://github.com/longyou-xsl/gaokao-volunteer) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
731. [LouisLu010/organic-odyssey](https://github.com/LouisLu010/organic-odyssey) · ★0 · TypeScript — 有机漫游：以键线式流程图推理的高考有机合成闯关游戏
732. [LounaLi/Gaokaoweibosearchresults](https://github.com/LounaLi/Gaokaoweibosearchresults) · ★0 · — — 2021
733. [lovebicheng-arya/gaokao-fate](https://github.com/lovebicheng-arya/gaokao-fate) · ★0 · HTML — 无知之幕，高考恢复50年特别策划：随机重生再高考，你能上哪个大学？ 抽卡游戏。
734. [LoveElysia1314/study_time_optimizer](https://github.com/LoveElysia1314/study_time_optimizer) · ★0 · Python — 一个基于高考各科目特性以及边际效用等数学模型建立的课余学习时间分配求解器
735. [lovemisamo731-a11y/gaokao-japanese-essay-review](https://github.com/lovemisamo731-a11y/gaokao-japanese-essay-review) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
736. [lovemisamo731-a11y/gaokao-japanese-essay-review2](https://github.com/lovemisamo731-a11y/gaokao-japanese-essay-review2) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
737. [lovexyn0827/Private-Skills-In-High-School](https://github.com/lovexyn0827/Private-Skills-In-High-School) · ★0 · — — 自用的高考解题技巧
738. [lpyhdzx/Gaokao_GPT4_test](https://github.com/lpyhdzx/Gaokao_GPT4_test) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
739. [lrin0112/gaokaokeshihua](https://github.com/lrin0112/gaokaokeshihua) · ★0 · — — 测试
740. [lsq5507-art/gaokao-simulator](https://github.com/lsq5507-art/gaokao-simulator) · ★0 · — — gaokao
741. [luanche/gaokao-data](https://github.com/luanche/gaokao-data) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
742. [luckyruirui6-arch/gaokao-volunteer-system](https://github.com/luckyruirui6-arch/gaokao-volunteer-system) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
743. [Ludal-L/gaokao](https://github.com/Ludal-L/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
744. [lulugta887-lgtm/gaokaojiayou](https://github.com/lulugta887-lgtm/gaokaojiayou) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
745. [lunaAhhh/gaokao](https://github.com/lunaAhhh/gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
746. [Lunaive/gaokao-form](https://github.com/Lunaive/gaokao-form) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
747. [LushShadow0/gaokao-fortune](https://github.com/LushShadow0/gaokao-fortune) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
748. [lyc4614/gaokao-video-engine](https://github.com/lyc4614/gaokao-video-engine) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
749. [lyzbcy/gaokao-time-machine](https://github.com/lyzbcy/gaokao-time-machine) · ★0 · JavaScript — 🔮 高考分数时光机 - 把你当年的分数换算到2026年能上什么学校，开盲盒玩
750. [lzhuoyao188-hash/tianjin-gaokao-review](https://github.com/lzhuoyao188-hash/tianjin-gaokao-review) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
751. [Mahxx1128/gaokao-volunteer](https://github.com/Mahxx1128/gaokao-volunteer) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
752. [Mahxx1128/gaokao-volunteer-science](https://github.com/Mahxx1128/gaokao-volunteer-science) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
753. [Mamong/GaoKaoRecite](https://github.com/Mamong/GaoKaoRecite) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
754. [manmonthW/gaokao-canmou](https://github.com/manmonthW/gaokao-canmou) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
755. [manzhouli1/gaokao-test](https://github.com/manzhouli1/gaokao-test) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
756. [Maobibi/Gaokaopedia_Miniprogram](https://github.com/Maobibi/Gaokaopedia_Miniprogram) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
757. [Maoshuyong/gaokao-expert](https://github.com/Maoshuyong/gaokao-expert) · ★0 · CSS — （作者未填写描述；仓库名指向高考主题，主要语言：CSS）
758. [markttw5160/gaokao-russian-vocab](https://github.com/markttw5160/gaokao-russian-vocab) · ★0 · Lua — （作者未填写描述；仓库名指向高考主题，主要语言：Lua）
759. [Masamune-Izumi/gaokao660](https://github.com/Masamune-Izumi/gaokao660) · ★0 · Jupyter Notebook — Config files for my GitHub profile.
760. [Masamune-Izumi/gaokao660.github.io](https://github.com/Masamune-Izumi/gaokao660.github.io) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
761. [maxine08042/-gaokao-review](https://github.com/maxine08042/-gaokao-review) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
762. [maxine08042/gaokao-mistake](https://github.com/maxine08042/gaokao-mistake) · ★0 · HTML — 帮助你高考错题整理
763. [maxlchien/Gaokao-Data-Analysis](https://github.com/maxlchien/Gaokao-Data-Analysis) · ★0 · Jupyter Notebook — Code used for analysis of population and education statistics in China, for a paper in Princeton's WRI115: Badlands seminar.
764. [MC24XU/-2025-gaokao-assistance](https://github.com/MC24XU/-2025-gaokao-assistance) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
765. [mcjc4/courseware](https://github.com/mcjc4/courseware) · ★0 · HTML — 高考解题课件统一仓库 · 单文件 HTML 课件集合（Fresh Gradient 教育风）
766. [mcjc4/gaokao](https://github.com/mcjc4/gaokao) · ★0 · HTML — 高考学习目标管理台
767. [mdj1122/gaokao-policy-guide](https://github.com/mdj1122/gaokao-policy-guide) · ★0 · HTML — 各地区高考政策——31省高考制度与升学途径全解
768. [Meiosis7/ion-driving-force-2026](https://github.com/Meiosis7/ion-driving-force-2026) · ★0 · TypeScript — 2026山东高考生物第18题：离子驱动力与膜电位动态说题演示
769. [meltflake/gaokao-guide](https://github.com/meltflake/gaokao-guide) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
770. [mengcady/anshun-gaokao-weather](https://github.com/mengcady/anshun-gaokao-weather) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
771. [menghuainanfang/BWBM](https://github.com/menghuainanfang/BWBM) · ★0 · JavaScript — 白纸高考游戏扩展项目
772. [meshnet-sh/gaokao_vocab_highlighter](https://github.com/meshnet-sh/gaokao_vocab_highlighter) · ★0 · JavaScript — small tools for english words learning
773. [MGLbest/gaokao-recommender](https://github.com/MGLbest/gaokao-recommender) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
774. [mgoann/gaokaodps](https://github.com/mgoann/gaokaodps) · ★0 · Java — gaokaodps
775. [mid-asades/mid-asades](https://github.com/mid-asades/mid-asades) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
776. [mid-asades/mid-asades-resources-01](https://github.com/mid-asades/mid-asades-resources-01) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
777. [mid-asades/mid-asades-resources-03](https://github.com/mid-asades/mid-asades-resources-03) · ★0 · — — 媽媽陪兒子高考短劇免費線上播放 - 天短劇庫_獨家高能沉浸式AI短劇 |
778. [mid-asades/mid-asades-resources-04](https://github.com/mid-asades/mid-asades-resources-04) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
779. [mid-asades/mid-asades-resources-06](https://github.com/mid-asades/mid-asades-resources-06) · ★0 · — — 媽媽陪兒子高考短劇免費線上播放 - 天短劇庫_獨家高能沉浸式AI短劇 |
780. [mid-asades/mid-asades-resources-08](https://github.com/mid-asades/mid-asades-resources-08) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
781. [miguel-zeng/gaokao-candy](https://github.com/miguel-zeng/gaokao-candy) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
782. [MikeYu414/GaoKaoWin](https://github.com/MikeYu414/GaoKaoWin) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
783. [mingchuxue/qingjin](https://github.com/mingchuxue/qingjin) · ★0 · JavaScript — 青衿 · 高考冲刺
784. [minxin-study/gaokao-assets](https://github.com/minxin-study/gaokao-assets) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
785. [MirrorChilde/bless](https://github.com/MirrorChilde/bless) · ★0 · HTML — 给2003班的高考祝福
786. [missgoon/gaokao](https://github.com/missgoon/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
787. [MisterBoole/gaokao](https://github.com/MisterBoole/gaokao) · ★0 · HTML — 高考测试
788. [mlinyun/GaoKaoBlessing](https://github.com/mlinyun/GaoKaoBlessing) · ★0 · Java — 一个专为高考学生和家长设计的现代化祈福应用，采用 Material Design 3 设计语言，提供完整的学生管理、祈福许愿、祈福墙分享等功能。
789. [MM-miao11/hebei-gaokao-sync](https://github.com/MM-miao11/hebei-gaokao-sync) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
790. [mofa-org/mofa-gaokao](https://github.com/mofa-org/mofa-gaokao) · ★0 · CSS — 圆锥曲线专题 — Interactive Conic Sections for Gaokao (高考数学)
791. [mohibulkhan798-rgb/gaokao-English-Grammar](https://github.com/mohibulkhan798-rgb/gaokao-English-Grammar) · ★0 · HTML — Private Use
792. [momo7110021/MM_project5-_gaokao](https://github.com/momo7110021/MM_project5-_gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
793. [monaemmia/gaokao-volunteer-advisor](https://github.com/monaemmia/gaokao-volunteer-advisor) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
794. [monkeyfvcker666-arch/gaokao-toB](https://github.com/monkeyfvcker666-arch/gaokao-toB) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
795. [moompie666-bot/gaokao-preference-survey](https://github.com/moompie666-bot/gaokao-preference-survey) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
796. [MrH2T/GaokaoCollection](https://github.com/MrH2T/GaokaoCollection) · ★0 · Python — Slices of problems management for Gaokao
797. [mrjlaoshi/gaokao-tool](https://github.com/mrjlaoshi/gaokao-tool) · ★0 · — — A tool for
798. [mtdxio/gaokao-flashcard](https://github.com/mtdxio/gaokao-flashcard) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
799. [MTTMONICA/gaokao](https://github.com/MTTMONICA/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
800. [MuRongxin/2026ManimCEProjects](https://github.com/MuRongxin/2026ManimCEProjects) · ★0 · Python — 2026 高考数学manim
801. [muyanL/gaokaoHtmlManage](https://github.com/muyanL/gaokaoHtmlManage) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
802. [mysuim/gaokao](https://github.com/mysuim/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
803. [mz666666666666/gaokao-volunteer](https://github.com/mz666666666666/gaokao-volunteer) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
804. [n1429336606/gaokao-yuwen-blueprint](https://github.com/n1429336606/gaokao-yuwen-blueprint) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
805. [na57/gk](https://github.com/na57/gk) · ★0 · HTML — 备战高考
806. [ndcjhba/gkzy](https://github.com/ndcjhba/gkzy) · ★0 · — — 高考
807. [nephen/gaokao-cheer](https://github.com/nephen/gaokao-cheer) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
808. [neuqdxq/gaokao-recommend](https://github.com/neuqdxq/gaokao-recommend) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
809. [niannian01-dol/gaokao-volunteer](https://github.com/niannian01-dol/gaokao-volunteer) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
810. [ninki51/gaokao2026](https://github.com/ninki51/gaokao2026) · ★0 · — — 2026高考
811. [niuyi1017/gaokao-bot](https://github.com/niuyi1017/gaokao-bot) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
812. [nizhenji-del/gaokao2027](https://github.com/nizhenji-del/gaokao2027) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
813. [njuxumq/gaokao-essay-guide](https://github.com/njuxumq/gaokao-essay-guide) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
814. [nnzbz/gaokao](https://github.com/nnzbz/gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
815. [NokAir/tianjin-electrolysis-lab](https://github.com/NokAir/tianjin-electrolysis-lab) · ★0 · HTML — 天津高考电解池交互模型
816. [Nurxat21/xinjiang-gaokao-volunteer](https://github.com/Nurxat21/xinjiang-gaokao-volunteer) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
817. [NWSUAFdigo/Gaokao](https://github.com/NWSUAFdigo/Gaokao) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
818. [oaolol/gaokao-site](https://github.com/oaolol/gaokao-site) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
819. [obs678/obs678.github.io](https://github.com/obs678/obs678.github.io) · ★0 · HTML — 高考加油
820. [ok0755/chsi_gaokao](https://github.com/ok0755/chsi_gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
821. [ok0755/Sina_gaokao](https://github.com/ok0755/Sina_gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
822. [oliveryounger/gaokao-essay-simulator-2026-06-27](https://github.com/oliveryounger/gaokao-essay-simulator-2026-06-27) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
823. [oliveryounger/gaokao-volunteer-simulator-2026-06-27](https://github.com/oliveryounger/gaokao-volunteer-simulator-2026-06-27) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
824. [onecow701/-](https://github.com/onecow701/-) · ★0 · — — 北京2020高考题第21题第三问
825. [onecow701/lassification-framework-and-symbolic-representation-of-the-overall-situation.](https://github.com/onecow701/lassification-framework-and-symbolic-representation-of-the-overall-situation.) · ★0 · — — 北京2020高考题21题第三问
826. [oswardlx/sourceMark](https://github.com/oswardlx/sourceMark) · ★0 · Java — 高考成绩6选三，赋分逻辑实现，排名查询
827. [our-future-site/gaokao_materials](https://github.com/our-future-site/gaokao_materials) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
828. [ouuiua/gaokao-query](https://github.com/ouuiua/gaokao-query) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
829. [Panda-li-cyber/2026gaokao2](https://github.com/Panda-li-cyber/2026gaokao2) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
830. [panxiao2014/gaokao](https://github.com/panxiao2014/gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
831. [Peazeved24/GaoKao](https://github.com/Peazeved24/GaoKao) · ★0 · C — the way i like to start my day .
832. [peishi-ib/peishi-ib](https://github.com/peishi-ib/peishi-ib) · ★0 · — — 吳佩璽 | 雙證照保險經紀人 | 經建行政高考榜首、政大行管碩士 | 提供專業保單規劃與理賠諮詢
833. [pellx/gaokao-courseware-projectfile](https://github.com/pellx/gaokao-courseware-projectfile) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
834. [pengluday/agengt_gaokao](https://github.com/pengluday/agengt_gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
835. [Phaenarete-Project/MathGaokao](https://github.com/Phaenarete-Project/MathGaokao) · ★0 · — — 高考数学数字档案馆
836. [pikamin/gaokao-volunteer-service](https://github.com/pikamin/gaokao-volunteer-service) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
837. [pingji2016/gaokao](https://github.com/pingji2016/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
838. [playersky-sfr/wsp](https://github.com/playersky-sfr/wsp) · ★0 · HTML — a weekly study planner for better planning tasks during summer holiday
839. [plutolujh/dumuqiao](https://github.com/plutolujh/dumuqiao) · ★0 · HTML — something about gaokao in China
840. [polaris-cyx/cn-gaokao-graph](https://github.com/polaris-cyx/cn-gaokao-graph) · ★0 · JavaScript — 高中数学（必修+选择性必修）、高中物理、英语（初中七至九年级+高中）知识图谱与自适应诊断
841. [polaris-cyx/shijie-gaokao](https://github.com/polaris-cyx/shijie-gaokao) · ★0 · HTML — 拾阶 · 高中学习与备考
842. [polaris-cyx/shijie-gaokao-source](https://github.com/polaris-cyx/shijie-gaokao-source) · ★0 · JavaScript — 拾阶 · 高中学习与备考（源码仓库）
843. [polinzhuo115/stoneGaokao](https://github.com/polinzhuo115/stoneGaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
844. [portillajorshua-jpg/my-gaokao-tiku](https://github.com/portillajorshua-jpg/my-gaokao-tiku) · ★0 · SCSS — my-gaokao-tiku
845. [promise-as/lianzhangaokao](https://github.com/promise-as/lianzhangaokao) · ★0 · HTML — 联展高考
846. [Prosper333/gaokao-nixi-system](https://github.com/Prosper333/gaokao-nixi-system) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
847. [psteve66/gaokao-form](https://github.com/psteve66/gaokao-form) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
848. [PVmuLizN/gaokao-college-entrance-prediction](https://github.com/PVmuLizN/gaokao-college-entrance-prediction) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
849. [py235/gaokao](https://github.com/py235/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
850. [pym433/gaokao-essay](https://github.com/pym433/gaokao-essay) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
851. [PZQ-ship-it/gaokaollm-v2](https://github.com/PZQ-ship-it/gaokaollm-v2) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
852. [PZQ-ship-it/gaokaollmmodel](https://github.com/PZQ-ship-it/gaokaollmmodel) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
853. [QGDBQ/gaokao_data](https://github.com/QGDBQ/gaokao_data) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
854. [QIGUAILEDE/if-you-insist-on-biology-after-gaokao](https://github.com/QIGUAILEDE/if-you-insist-on-biology-after-gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
855. [qinhong919/gaokao-volunteer-site](https://github.com/qinhong919/gaokao-volunteer-site) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
856. [qinjobs/GaoKaoVocab](https://github.com/qinjobs/GaoKaoVocab) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
857. [qinyfboy/-](https://github.com/qinyfboy/-) · ★0 · HTML — 陕西高考题动量题
858. [QiShan-star/gaokao](https://github.com/QiShan-star/gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
859. [qishang/HishSchoolEnlisgh](https://github.com/qishang/HishSchoolEnlisgh) · ★0 · Objective-C — 高考英语
860. [qiyuxi24/you-need-an-opponent](https://github.com/qiyuxi24/you-need-an-opponent) · ★0 · JavaScript — 《你写不好议论文，是因为你没有对手》—— 一本讲议论文到底该怎么想的书，全文开源
861. [QjCu/Gaokao-Analysis](https://github.com/QjCu/Gaokao-Analysis) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
862. [QJQA/gaokaozuowen-trainer](https://github.com/QJQA/gaokaozuowen-trainer) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
863. [Ql111456/gaokao](https://github.com/Ql111456/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
864. [qlftng/gaokao-backend](https://github.com/qlftng/gaokao-backend) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
865. [qlftng/gaokao-frontend](https://github.com/qlftng/gaokao-frontend) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
866. [qq1263632494/-](https://github.com/qq1263632494/-) · ★0 · Java — 收录近几年河南一本高考数据
867. [qqwwqq0909/com.ongmaker.GaoKaoapk](https://github.com/qqwwqq0909/com.ongmaker.GaoKaoapk) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
868. [qt45708-create/gaokao-model-lab](https://github.com/qt45708-create/gaokao-model-lab) · ★0 · HTML — 高中九科学习馆：旧地址迁移入口，仅含到兑换站的链接
869. [queenawang2008/lintu-gaokao](https://github.com/queenawang2008/lintu-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
870. [qwe914546200/Gaokao-Volunteer-System](https://github.com/qwe914546200/Gaokao-Volunteer-System) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
871. [qwqe198/Gaokao-Tree-ch](https://github.com/qwqe198/Gaokao-Tree-ch) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
872. [r5tprz5bmw-sketch/gaokao-quiz](https://github.com/r5tprz5bmw-sketch/gaokao-quiz) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
873. [raikeszhang2-sudo/gaokao-vocab](https://github.com/raikeszhang2-sudo/gaokao-vocab) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
874. [Rainbowailing/gaokao-math-notes](https://github.com/Rainbowailing/gaokao-math-notes) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
875. [randyguogithub/mcqueen-gaokao](https://github.com/randyguogithub/mcqueen-gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
876. [ray-27-yang/C-learningcode](https://github.com/ray-27-yang/C-learningcode) · ★0 · C — 这是高考毕业暑假学习C语言的代码，课程有cs50，鹏哥c语言和翁恺c语言，课程学习都不完整，当时一会儿这一会儿那的，但还是在暑假把c基础学完了
877. [RAY-XU77/gaokao-chinese-review](https://github.com/RAY-XU77/gaokao-chinese-review) · ★0 · JavaScript — ???????? - ??125?
878. [Ray233333333/gaokao](https://github.com/Ray233333333/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
879. [renjingnihao/gaokao](https://github.com/renjingnihao/gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
880. [renjingnihao/gaokaowork](https://github.com/renjingnihao/gaokaowork) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
881. [rentalent000-lab/gaokao-2026-to-2025data](https://github.com/rentalent000-lab/gaokao-2026-to-2025data) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
882. [rentalent000-lab/gaokao-lite](https://github.com/rentalent000-lab/gaokao-lite) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
883. [RePinkert/Gaokao-like](https://github.com/RePinkert/Gaokao-like) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
884. [ricardohli0511-collab/gaokao-db](https://github.com/ricardohli0511-collab/gaokao-db) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
885. [Richard6666/CS-Study](https://github.com/Richard6666/CS-Study) · ★0 · — — 分享一下这4年来的经验，给刚刚结束高考的学弟学妹们一点学习经验
886. [RichardLiu-sudo/gaokao-study-abroad](https://github.com/RichardLiu-sudo/gaokao-study-abroad) · ★0 · HTML — 高考分 · 留学去向速查 - 输入分数查看能去哪留学
887. [Riversnow0505/chinese-education-reform](https://github.com/Riversnow0505/chinese-education-reform) · ★0 · HTML — 语文教育改革深度分析 - 从2026中高考改革看十年学习路线图
888. [robinzhao122/population-vs-gaokao](https://github.com/robinzhao122/population-vs-gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
889. [rock97/gaokao](https://github.com/rock97/gaokao) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
890. [RodenLuo/Gaokao2017](https://github.com/RodenLuo/Gaokao2017) · ★0 · — — 武汉市第十五中学2017高考助力视频
891. [rookie6/GaoKaoTong](https://github.com/rookie6/GaoKaoTong) · ★0 · CSS — （作者未填写描述；仓库名指向高考主题，主要语言：CSS）
892. [RookieHaOo/gaokao.github.io](https://github.com/RookieHaOo/gaokao.github.io) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
893. [Roujing/GaoKao-and-Gender-Difference](https://github.com/Roujing/GaoKao-and-Gender-Difference) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
894. [RUII1208/gaokao](https://github.com/RUII1208/gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
895. [RyanCZJ/future-planner](https://github.com/RyanCZJ/future-planner) · ★0 · — — 高考生未来规划平行世界生成器
896. [s1148071-pixel/gaokao-english-reading-trainer](https://github.com/s1148071-pixel/gaokao-english-reading-trainer) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
897. [sailman99/gaokao](https://github.com/sailman99/gaokao) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
898. [samawong/search_gaokao](https://github.com/samawong/search_gaokao) · ★0 · C++ — （作者未填写描述；仓库名指向高考主题，主要语言：C++）
899. [samzhuang07/gaokao-volunteer](https://github.com/samzhuang07/gaokao-volunteer) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
900. [San-Y108/gaokao-school-life-compass](https://github.com/San-Y108/gaokao-school-life-compass) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
901. [sanmdfg/gaokao](https://github.com/sanmdfg/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
902. [santirfi/santirfi-resources-02](https://github.com/santirfi/santirfi-resources-02) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
903. [Savlgoodman/AiGaokaoConsultant](https://github.com/Savlgoodman/AiGaokaoConsultant) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
904. [scmmm/GaokaoMarketBoard](https://github.com/scmmm/GaokaoMarketBoard) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
905. [sdgedfegw/1952-2023-quanguo-gaokao-zhuangyuan](https://github.com/sdgedfegw/1952-2023-quanguo-gaokao-zhuangyuan) · ★0 · — — 1952年-2023年全国高考状元
906. [sdgedfegw/gaokao](https://github.com/sdgedfegw/gaokao) · ★0 · — — reference
907. [sdxbrenwenban-arch/education-gaokao](https://github.com/sdxbrenwenban-arch/education-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
908. [seanlee819/gaokao-advisor](https://github.com/seanlee819/gaokao-advisor) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
909. [secretxinlei/gaokao](https://github.com/secretxinlei/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
910. [seecrazy/gaokao-math-baodian](https://github.com/seecrazy/gaokao-math-baodian) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
911. [seecrazy/gaokao-physics-baodian](https://github.com/seecrazy/gaokao-physics-baodian) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
912. [shakenetwork/gaokao-reading-quiz](https://github.com/shakenetwork/gaokao-reading-quiz) · ★0 · HTML — 高考英语阅读理解急救篇B站版 有视频广告嫌疑
913. [shallow325/gaokao](https://github.com/shallow325/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
914. [shamekaeguiazmq-bot/gaokao-teacher-demo](https://github.com/shamekaeguiazmq-bot/gaokao-teacher-demo) · ★0 · HTML — 高考备考教师端演示
915. [shanru-wang/gaokaoenglish](https://github.com/shanru-wang/gaokaoenglish) · ★0 · Rich Text Format — （作者未填写描述；仓库名指向高考主题，主要语言：Rich Text Format）
916. [shenxiu666/jx-gaokao-majors-collector](https://github.com/shenxiu666/jx-gaokao-majors-collector) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
917. [sherpahu/sherpahu](https://github.com/sherpahu/sherpahu) · ★0 · — — 高考后暑假做的算法题
918. [shiz23230-tech/GAOKAO](https://github.com/shiz23230-tech/GAOKAO) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
919. [shiz23230-tech/gaokao-volunteer](https://github.com/shiz23230-tech/gaokao-volunteer) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
920. [shiz23230-tech/gaokao-volunteer2](https://github.com/shiz23230-tech/gaokao-volunteer2) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
921. [shiz23230-tech/gaokao-volunteer3](https://github.com/shiz23230-tech/gaokao-volunteer3) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
922. [shuiyuebingdian/word-rush](https://github.com/shuiyuebingdian/word-rush) · ★0 · JavaScript — Word Rush | Gaokao English vocabulary duel for two players
923. [shutiaohh1122-lab/gaokao](https://github.com/shutiaohh1122-lab/gaokao) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
924. [SilencerJoker/gaokaomap](https://github.com/SilencerJoker/gaokaomap) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
925. [SilverGrox/Gaokao-vocab-test](https://github.com/SilverGrox/Gaokao-vocab-test) · ★0 · JavaScript — Gaokao-vocab-test
926. [silverljh/gaokao](https://github.com/silverljh/gaokao) · ★0 · Java — gaokao
927. [sissc0731/gaokao-volunteer-tool](https://github.com/sissc0731/gaokao-volunteer-tool) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
928. [six-w/visualn](https://github.com/six-w/visualn) · ★0 · JavaScript — 高考可视化大屏
929. [sixhalls/gaokao-helper](https://github.com/sixhalls/gaokao-helper) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
930. [siyepeng74-sys/gaokao](https://github.com/siyepeng74-sys/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
931. [siyepeng74-sys/gaokao-resoure](https://github.com/siyepeng74-sys/gaokao-resoure) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
932. [siyepeng74-sys/gaokao-resoures](https://github.com/siyepeng74-sys/gaokao-resoures) · ★0 · — — gaokao
933. [SleepAtHome/Beidou](https://github.com/SleepAtHome/Beidou) · ★0 · JavaScript — 北斗星高考网
934. [slembr/slembr](https://github.com/slembr/slembr) · ★0 · — — 媽媽陪兒子高考短劇免費線上播放 - 天短劇庫_獨家高能沉浸式AI短劇 |
935. [slembr/slembr-resources-01](https://github.com/slembr/slembr-resources-01) · ★0 · — — 媽媽陪兒子高考短劇免費線上播放 - 天短劇庫_獨家高能沉浸式AI短劇 |
936. [slembr/slembr-resources-04](https://github.com/slembr/slembr-resources-04) · ★0 · — — 媽媽陪兒子高考短劇免費線上播放 - 天短劇庫_獨家高能沉浸式AI短劇 |
937. [slembr/slembr-resources-05](https://github.com/slembr/slembr-resources-05) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
938. [slembr/slembr-resources-07](https://github.com/slembr/slembr-resources-07) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
939. [slembr/slembr-resources-08](https://github.com/slembr/slembr-resources-08) · ★0 · — — 媽媽陪兒子高考短劇免費線上播放 - 天短劇庫_獨家高能沉浸式AI短劇 |
940. [slowlydance2me/retake-test](https://github.com/slowlydance2me/retake-test) · ★0 · HTML — 高考复读深度评估测试
941. [smithrichardlvzzw4489-ops/gaokao](https://github.com/smithrichardlvzzw4489-ops/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
942. [snowden-fu/gaokao_info](https://github.com/snowden-fu/gaokao_info) · ★0 · Jupyter Notebook — gaokao_info, only for HLJ
943. [Socn/Gaokao-frontend](https://github.com/Socn/Gaokao-frontend) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
944. [SomeVincentZyuMaths/2020_new_gaokao_1_q16](https://github.com/SomeVincentZyuMaths/2020_new_gaokao_1_q16) · ★0 · Python — 2020 新高考I卷第16题 球截侧面交线长：Manim 3D 动画、晓晓配音与成片
945. [sonygod/Math2024GD](https://github.com/sonygod/Math2024GD) · ★0 · — — 广东数学高考题python程序模拟解答
946. [soslane/english](https://github.com/soslane/english) · ★0 · — — 高考英语
947. [SousekiL/GaoKao](https://github.com/SousekiL/GaoKao) · ★0 · R — （作者未填写描述；仓库名指向高考主题，主要语言：R）
948. [sqrs1221/ruoshui-gaokao-math-library](https://github.com/sqrs1221/ruoshui-gaokao-math-library) · ★0 · TeX — （作者未填写描述；仓库名指向高考主题，主要语言：TeX）
949. [starthong/git-gitee.com-start-hong-gaokao_marking_system](https://github.com/starthong/git-gitee.com-start-hong-gaokao_marking_system) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
950. [SteveTaizhou/gaokaomaths](https://github.com/SteveTaizhou/gaokaomaths) · ★0 · TeX — （作者未填写描述；仓库名指向高考主题，主要语言：TeX）
951. [straw3286/gaokao.github.io](https://github.com/straw3286/gaokao.github.io) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
952. [StupidSeven/GoalFinder-Gaokao](https://github.com/StupidSeven/GoalFinder-Gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
953. [Su3Ans4id/gaokao-wall](https://github.com/Su3Ans4id/gaokao-wall) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
954. [sunfmin/digest-pdf](https://github.com/sunfmin/digest-pdf) · ★0 · Python — PDF ingestion for the Gaokao project
955. [SUNhui918/geo-gaokao](https://github.com/SUNhui918/geo-gaokao) · ★0 · JavaScript — geo-gaokao geography resources
956. [sunjinyang52-eng/gx-gaokao-sister-2026](https://github.com/sunjinyang52-eng/gx-gaokao-sister-2026) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
957. [sunwan523/gaokao](https://github.com/sunwan523/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
958. [suny-neu/gaokao-essay-backend](https://github.com/suny-neu/gaokao-essay-backend) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
959. [swdiiler/shenzhen-high-school-report](https://github.com/swdiiler/shenzhen-high-school-report) · ★0 · HTML — 深圳排名前50高中近3年高考成绩分析报告
960. [swingboat/hao-hao-study](https://github.com/swingboat/hao-hao-study) · ★0 · TypeScript — Best wishes for excellent results in the 2027 Gaokao!
961. [sxian5356/gaokao](https://github.com/sxian5356/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
962. [Szhang2025/gaokaoshuxue](https://github.com/Szhang2025/gaokaoshuxue) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
963. [Szhang2025/Gaokaozuowen](https://github.com/Szhang2025/Gaokaozuowen) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
964. [tabbycat7/reversal-city-course](https://github.com/tabbycat7/reversal-city-course) · ★0 · TypeScript — 面向高中生的辛普森悖论互动课程：40幕城市探索、因果推理与17分高考模式
965. [tangliangdong/2017-](https://github.com/tangliangdong/2017-) · ★0 · CSS — 2017介绍杭电信工，给新生高考加油
966. [tanpeiwen1979/38days-gaokao-words-book2](https://github.com/tanpeiwen1979/38days-gaokao-words-book2) · ★0 · — — 38天背完高考3500词 · 第2册：建筑结构主题，原创儿歌 + 水彩绘本 + 音标词卡，共30个高频词
967. [tanpw/gaokaoyushuyingwuhuashenglidizheng--](https://github.com/tanpw/gaokaoyushuyingwuhuashenglidizheng--) · ★0 · — — gaokaoyushuyingwuhuashenglidizheng-高考语文数学英语物理化学生物历史地理政治
968. [tanss0511-alt/gaokao-live](https://github.com/tanss0511-alt/gaokao-live) · ★0 · HTML — 高考最前线备用入口：实时连接与只读快照
969. [teddyyo/rank](https://github.com/teddyyo/rank) · ★0 · JavaScript — 高考排志願
970. [TheFifthTeam/Gaokao-manage](https://github.com/TheFifthTeam/Gaokao-manage) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
971. [theresam931/gaokaotimer](https://github.com/theresam931/gaokaotimer) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
972. [thevibepei/2018CUCGrade](https://github.com/thevibepei/2018CUCGrade) · ★0 · Jupyter Notebook — Pyechart 的高考成绩数据处理与可视化例子
973. [thisDy/gaokao-mindmap-3](https://github.com/thisDy/gaokao-mindmap-3) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
974. [ThisIsSoMe/gaokao-simulator-lite](https://github.com/ThisIsSoMe/gaokao-simulator-lite) · ★0 · Python — Back to senior high school, meet your old days. 回到高中，即可启程！
975. [tiankongzhise/gaokao_school](https://github.com/tiankongzhise/gaokao_school) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
976. [tianlandis/2026--------](https://github.com/tianlandis/2026--------) · ★0 · Python — 2026山东艺术高考
977. [Tienhoayu/universities-select](https://github.com/Tienhoayu/universities-select) · ★0 · — — 山东高考620[理]
978. [TLPxiaowangzi/gaokao-advice](https://github.com/TLPxiaowangzi/gaokao-advice) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
979. [TodayHu1/gaokaoinfo](https://github.com/TodayHu1/gaokaoinfo) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
980. [TodayHu1/gaokaomajorinfo](https://github.com/TodayHu1/gaokaomajorinfo) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
981. [tongl2/Huiwen_Gaokao_Profile_Photo_2019](https://github.com/tongl2/Huiwen_Gaokao_Profile_Photo_2019) · ★0 · HTML — 6/2/2019 Sunday
982. [touzi111/jiangxi-gaokao-2026](https://github.com/touzi111/jiangxi-gaokao-2026) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
983. [TSStudio/guidance-gaokao](https://github.com/TSStudio/guidance-gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
984. [TuTouPower/omni_powers](https://github.com/TuTouPower/omni_powers) · ★0 · Shell — Extracted from feng_gaokao/docs/harness with full git history
985. [tuu279/gaokaoshuxue](https://github.com/tuu279/gaokaoshuxue) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
986. [tuu279/gaokaoshuxuezhenti](https://github.com/tuu279/gaokaoshuxuezhenti) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
987. [tuvjhvhjhj/-](https://github.com/tuvjhvhjhj/-) · ★0 · — — 高考题目可视化
988. [twowarro/twowarro-resources-03](https://github.com/twowarro/twowarro-resources-03) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
989. [twowarro/twowarro-resources-05](https://github.com/twowarro/twowarro-resources-05) · ★0 · — — 媽媽陪兒子高考短劇免費線上播放 - 天短劇庫_獨家高能沉浸式AI短劇 |
990. [twowarro/twowarro-resources-06](https://github.com/twowarro/twowarro-resources-06) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
991. [twowarro/twowarro-resources-07](https://github.com/twowarro/twowarro-resources-07) · ★0 · — — 媽媽陪兒子高考短劇免費線上播放 - 天短劇庫_獨家高能沉浸式AI短劇 |
992. [Uae619/jp-gaokao](https://github.com/Uae619/jp-gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
993. [UncleMarkNew/gaokao](https://github.com/UncleMarkNew/gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
994. [unwiser/gaokao-career-plan](https://github.com/unwiser/gaokao-career-plan) · ★0 · Python — 高考职业规划skills
995. [Uranus-Queen/gaokao-analysis](https://github.com/Uranus-Queen/gaokao-analysis) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
996. [Uranus-Queen/gaokao-db](https://github.com/Uranus-Queen/gaokao-db) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
997. [user66616/gaokao-math-formulas](https://github.com/user66616/gaokao-math-formulas) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
998. [ustcwq/GAOKAO](https://github.com/ustcwq/GAOKAO) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
999. [vermilionrock/gaokao2026.github.io](https://github.com/vermilionrock/gaokao2026.github.io) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1000. [vijay-sun/gaokao-study-tools](https://github.com/vijay-sun/gaokao-study-tools) · ★0 · — — Open-source study tools for high school students.
1001. [Vincent-superman/gaokao2026](https://github.com/Vincent-superman/gaokao2026) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1002. [vio-let/projet_LSTM](https://github.com/vio-let/projet_LSTM) · ★0 · Python — 基于LSTM算法对高考成绩和位次进行预测
1003. [viyaisfresh/Gaokao](https://github.com/viyaisfresh/Gaokao) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
1004. [vn0713500-lgtm/gaokao-study-tool](https://github.com/vn0713500-lgtm/gaokao-study-tool) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1005. [VVS520/Ace-Your-Gaokao](https://github.com/VVS520/Ace-Your-Gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1006. [vyduy9405-alt/gaokao-roadmap](https://github.com/vyduy9405-alt/gaokao-roadmap) · ★0 · HTML — 通往清华的三年高考作战图谱，单个 HTML 文件，手机也能看
1007. [w79j28/gaokaozy_html](https://github.com/w79j28/gaokaozy_html) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1008. [waixiaoye/yyc](https://github.com/waixiaoye/yyc) · ★0 · — — gaokao-study
1009. [wallace080905-gif/gaokao-project](https://github.com/wallace080905-gif/gaokao-project) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1010. [Wan-Yuhan/kangkang-gaokao](https://github.com/Wan-Yuhan/kangkang-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1011. [Wandering/gaokao360-admin](https://github.com/Wandering/gaokao360-admin) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1012. [wang0717/gaokao](https://github.com/wang0717/gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1013. [wang11242/gk-fuben](https://github.com/wang11242/gk-fuben) · ★0 · JavaScript — Gaokao Fuben - open study workbench
1014. [wang79j28/gaokao_html](https://github.com/wang79j28/gaokao_html) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1015. [wangbuddle/2026gaokao](https://github.com/wangbuddle/2026gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1016. [wangdwn/gaokao.github.io](https://github.com/wangdwn/gaokao.github.io) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1017. [wangg0/gkinn](https://github.com/wangg0/gkinn) · ★0 · HTML — 高考客栈
1018. [wangjiezhe/2022gaokao](https://github.com/wangjiezhe/2022gaokao) · ★0 · TeX — （作者未填写描述；仓库名指向高考主题，主要语言：TeX）
1019. [WangMiao-577/Video-gaokao-19-3-](https://github.com/WangMiao-577/Video-gaokao-19-3-) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1020. [wangqiuzhuang/gaokao-h5](https://github.com/wangqiuzhuang/gaokao-h5) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1021. [wangrongyao-bit/yingyongwen](https://github.com/wangrongyao-bit/yingyongwen) · ★0 · HTML — 高考应用文
1022. [wangxing509/gaokao-helper](https://github.com/wangxing509/gaokao-helper) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1023. [wangzai123456098765/gaokao](https://github.com/wangzai123456098765/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1024. [wangzehui0510/gaokao-sprint-seven-days](https://github.com/wangzehui0510/gaokao-sprint-seven-days) · ★0 · GDScript — （作者未填写描述；仓库名指向高考主题，主要语言：GDScript）
1025. [wave8-maker/zaizhan-gaokao](https://github.com/wave8-maker/zaizhan-gaokao) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
1026. [wch1007/Gaokao](https://github.com/wch1007/Gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1027. [weilelongqixin/tj-gaokao](https://github.com/weilelongqixin/tj-gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1028. [weiyang-dai/GaoKao](https://github.com/weiyang-dai/GaoKao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1029. [weiyang-dai/GaoKaoView](https://github.com/weiyang-dai/GaoKaoView) · ★0 · Vue — "高考数据可视化项目"
1030. [wenxuan451/gaokao-chinese-g10-map](https://github.com/wenxuan451/gaokao-chinese-g10-map) · ★0 · HTML — ?????????????
1031. [wenxuan451/gaokao-chinese-map](https://github.com/wenxuan451/gaokao-chinese-map) · ★0 · HTML — ????????????? - ?????????????
1032. [wenzhifang71-dot/gaokao](https://github.com/wenzhifang71-dot/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1033. [wheats2014/gaokao](https://github.com/wheats2014/gaokao) · ★0 · CSS — （作者未填写描述；仓库名指向高考主题，主要语言：CSS）
1034. [WhiteGiver-Plus/GaokaoArtifact](https://github.com/WhiteGiver-Plus/GaokaoArtifact) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
1035. [whocj/Gaokao](https://github.com/whocj/Gaokao) · ★0 · — — Gaokao
1036. [whpwwy/gd-gaokao-2027](https://github.com/whpwwy/gd-gaokao-2027) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
1037. [will2008/gaokao](https://github.com/will2008/gaokao) · ★0 · HTML — 高考物化生方向考点
1038. [Willanzhang/gaokao-words](https://github.com/Willanzhang/gaokao-words) · ★0 · TypeScript — Fun words game project
1039. [willsun5413/fujian-gaokao-2026](https://github.com/willsun5413/fujian-gaokao-2026) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1040. [windchime-heart/gaokao](https://github.com/windchime-heart/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1041. [witrer/astrbot_plugin_gaokao](https://github.com/witrer/astrbot_plugin_gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1042. [WJ-wq-png/WJ-wq-png.github.io](https://github.com/WJ-wq-png/WJ-wq-png.github.io) · ★0 · HTML — 新高考选科
1043. [wkh1234/gaokao-python](https://github.com/wkh1234/gaokao-python) · ★0 · Python — gaokao-python
1044. [woaicacsvv/gaokao](https://github.com/woaicacsvv/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1045. [wqquvm/gaokao](https://github.com/wqquvm/gaokao) · ★0 · — — gaokaotianbao for students
1046. [wrainbowdev/Gaokao-Retracer](https://github.com/wrainbowdev/Gaokao-Retracer) · ★0 · Python — Windows 本地高中学习经验助教
1047. [wrs617/gaokao-fraud-detection-qwen3-4b](https://github.com/wrs617/gaokao-fraud-detection-qwen3-4b) · ★0 · Python — Two-stage gaokao fraud call detection project based on Qwen3-4B-Instruct.
1048. [wsnd6666wsnd/gaokao](https://github.com/wsnd6666wsnd/gaokao) · ★0 · HTML — gaokao
1049. [wsx2020/gaokao2021](https://github.com/wsx2020/gaokao2021) · ★0 · — — 2021高考啦
1050. [wtr1234567/gaokao](https://github.com/wtr1234567/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1051. [WU-HAOTIAN34/gaokao-physical-animation](https://github.com/WU-HAOTIAN34/gaokao-physical-animation) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1052. [Wu1861/gaokao](https://github.com/Wu1861/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1053. [wulinglin/gaokao](https://github.com/wulinglin/gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1054. [wuxingye/gaokao](https://github.com/wuxingye/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1055. [wuzangye2023-droid/gaokao](https://github.com/wuzangye2023-droid/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1056. [wwfalcon/gaokao](https://github.com/wwfalcon/gaokao) · ★0 · — — gaokao ref
1057. [WXPacemaker/jilin-gaokao-helper](https://github.com/WXPacemaker/jilin-gaokao-helper) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
1058. [wxsunseas/gaokaoskill](https://github.com/wxsunseas/gaokaoskill) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1059. [wxy015513/Project](https://github.com/wxy015513/Project) · ★0 · — — 新高考项目
1060. [wychuang/gaokao-laptop-guide](https://github.com/wychuang/gaokao-laptop-guide) · ★0 · HTML — Static visual guide for comparing gaming laptops from a buyer-friendly spreadsheet.
1061. [wyldleard/wyldleard](https://github.com/wyldleard/wyldleard) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
1062. [wyldleard/wyldleard-resources-01](https://github.com/wyldleard/wyldleard-resources-01) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
1063. [wyldleard/wyldleard-resources-03](https://github.com/wyldleard/wyldleard-resources-03) · ★0 · — — 媽媽陪兒子高考短劇免費線上播放 - 天短劇庫_獨家高能沉浸式AI短劇 |
1064. [wyldleard/wyldleard-resources-04](https://github.com/wyldleard/wyldleard-resources-04) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
1065. [wyldleard/wyldleard-resources-06](https://github.com/wyldleard/wyldleard-resources-06) · ★0 · — — 媽媽陪兒子高考短劇免費線上播放 - 天短劇庫_獨家高能沉浸式AI短劇 |
1066. [wyldleard/wyldleard-resources-08](https://github.com/wyldleard/wyldleard-resources-08) · ★0 · — — 頂看劇 - ai短劇媽媽陪兒子高考_完整版全集免費線上觀看_高畫質無刪減 |
1067. [wyzsketch/gaokaoflask](https://github.com/wyzsketch/gaokaoflask) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1068. [wzy-zhiyu/poject_03](https://github.com/wzy-zhiyu/poject_03) · ★0 · CSS — 移动端适配+js交互高考案例
1069. [X-sin397/lean-gaokao-2026](https://github.com/X-sin397/lean-gaokao-2026) · ★0 · Lean — （作者未填写描述；仓库名指向高考主题，主要语言：Lean）
1070. [XavierY-an/Gaokao-Words](https://github.com/XavierY-an/Gaokao-Words) · ★0 · JavaScript — most commonly used words in gaokao ranked by frequency
1071. [XB134/gaokaokeshfx](https://github.com/XB134/gaokaokeshfx) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1072. [xiachunting1-glitch/gaokao-ticket](https://github.com/xiachunting1-glitch/gaokao-ticket) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1073. [xiangzhu626/gaokao](https://github.com/xiangzhu626/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1074. [Xiao-47/gaokao-site-test](https://github.com/Xiao-47/gaokao-site-test) · ★0 · CSS — （作者未填写描述；仓库名指向高考主题，主要语言：CSS）
1075. [xiaobaiswgta-cyber/gaokao-words](https://github.com/xiaobaiswgta-cyber/gaokao-words) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1076. [xiaobenyang-com/gaokao-expert](https://github.com/xiaobenyang-com/gaokao-expert) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1077. [xiaohan-svg/reciting-words](https://github.com/xiaohan-svg/reciting-words) · ★0 · — — Reciting Words - Ebbinghaus vocabulary PWA (CET4/CET6/GaoKao/Kaoyan)
1078. [xiaoliuhao/gaokao](https://github.com/xiaoliuhao/gaokao) · ★0 · PHP — （作者未填写描述；仓库名指向高考主题，主要语言：PHP）
1079. [xiaoliuhao/gaokaocms](https://github.com/xiaoliuhao/gaokaocms) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1080. [xiaoman-zhang258/gaokao-roadmap](https://github.com/xiaoman-zhang258/gaokao-roadmap) · ★0 · HTML — 通往清华的三年高考作战图谱，单个 HTML 文件，手机也能看
1081. [xiaoyu777/english-3000-words](https://github.com/xiaoyu777/english-3000-words) · ★0 · JavaScript — 高考拔高3000词 手机端学习应用
1082. [XiaoyuNoFish/freshman_1](https://github.com/XiaoyuNoFish/freshman_1) · ★0 · C++ — 高考后暑假看 C Primer Plus和大一上学期的课程代码
1083. [xiayeyufei/gaokao](https://github.com/xiayeyufei/gaokao) · ★0 · — — 666
1084. [xiayu012/yuanlian-gaokao](https://github.com/xiayu012/yuanlian-gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1085. [xiexiaoxiang/gaokaolianxi.github.io](https://github.com/xiexiaoxiang/gaokaolianxi.github.io) · ★0 · CSS — 实训
1086. [xin-yi33/gaokao-test](https://github.com/xin-yi33/gaokao-test) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1087. [xin627720-dotcom/gaokao-vocab-v2](https://github.com/xin627720-dotcom/gaokao-vocab-v2) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
1088. [XingpingWang007/gaokao](https://github.com/XingpingWang007/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1089. [XingpingWang007/gaokao2](https://github.com/XingpingWang007/gaokao2) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1090. [xiongcaigang/milewise](https://github.com/xiongcaigang/milewise) · ★0 · — — for mielwise gaokao project
1091. [XIWUHONG/gaokao688](https://github.com/XIWUHONG/gaokao688) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1092. [xixiAI2026/my-gaokao-page](https://github.com/xixiAI2026/my-gaokao-page) · ★0 · HTML — gaokao
1093. [xjirong121-cmyk/gaokao--learning](https://github.com/xjirong121-cmyk/gaokao--learning) · ★0 · — — 高考九科互动学习平台
1094. [xkangai/peking2019](https://github.com/xkangai/peking2019) · ★0 · Python — an implementation of Peking Gaokao Paper 2019 Longest Increasing Subseq
1095. [XKW-ENG/gaokao](https://github.com/XKW-ENG/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1096. [xlelou/test-gaokao](https://github.com/xlelou/test-gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1097. [xpalive/gaokao](https://github.com/xpalive/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1098. [Xqrion/Journey-of-Dream_wasted](https://github.com/Xqrion/Journey-of-Dream_wasted) · ★0 · C# — A Unity game created after the GaoKao
1099. [xuexue0128/new-start](https://github.com/xuexue0128/new-start) · ★0 · Python — 高考完自学python，网安
1100. [Xujiayin-cyber/gaokao-vocabulary-2000](https://github.com/Xujiayin-cyber/gaokao-vocabulary-2000) · ★0 · — — 高考英语高频2000词完整版 - Excel表格
1101. [Xuweiwei-66/gaokao_add_score_map](https://github.com/Xuweiwei-66/gaokao_add_score_map) · ★0 · HTML — Provide a detailed description of the ethnic minority bonus point scores for the Gaokao in each provincial-level administrative…
1102. [xuyunan1010-eng/GAOKAO-Japanese](https://github.com/xuyunan1010-eng/GAOKAO-Japanese) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1103. [xuzheng820/gaokao-ocr](https://github.com/xuzheng820/gaokao-ocr) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1104. [xxl20020416/gaokao-c](https://github.com/xxl20020416/gaokao-c) · ★0 · — — 高考pc端
1105. [xxl20020416/gaokao-m](https://github.com/xxl20020416/gaokao-m) · ★0 · Vue — 高考
1106. [xxyxt/gaokao](https://github.com/xxyxt/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1107. [xxzzxxBUPT/gaokaoDemo](https://github.com/xxzzxxBUPT/gaokaoDemo) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1108. [xyd-yl/gaokao-essay-generator](https://github.com/xyd-yl/gaokao-essay-generator) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1109. [xym760/GaoKao](https://github.com/xym760/GaoKao) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
1110. [xzbzq/2021gaokao](https://github.com/xzbzq/2021gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1111. [y08284271-boop/gaokao](https://github.com/y08284271-boop/gaokao) · ★0 · C++ — （作者未填写描述；仓库名指向高考主题，主要语言：C++）
1112. [yagamiratio/Gaokao-Helper](https://github.com/yagamiratio/Gaokao-Helper) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1113. [yagamiratio/gaokaohelper](https://github.com/yagamiratio/gaokaohelper) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1114. [Yang-TimXin/gaokao](https://github.com/Yang-TimXin/gaokao) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1115. [yanglina68/gaokao](https://github.com/yanglina68/gaokao) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
1116. [yangyaohope/boniu-gaokao-archive](https://github.com/yangyaohope/boniu-gaokao-archive) · ★0 · HTML — 个人阅读用途：微博话题 #波妞的高考# 博文图文归档与教育经验整理
1117. [yangzhuoyu91-coder/gaokao-prep](https://github.com/yangzhuoyu91-coder/gaokao-prep) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1118. [yanqinjian77-debug/gaokao-intake-site](https://github.com/yanqinjian77-debug/gaokao-intake-site) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1119. [yanxht/gaokao-major-intelligence](https://github.com/yanxht/gaokao-major-intelligence) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1120. [yanyuxuan968-png/en-recite](https://github.com/yanyuxuan968-png/en-recite) · ★0 · HTML — 高中英语背诵 (高考3500词) · 可装到手机主屏离线使用
1121. [yaxiyi/gaokao](https://github.com/yaxiyi/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1122. [yazh-zy/GAOKAO](https://github.com/yazh-zy/GAOKAO) · ★0 · Java — （作者未填写描述；仓库名指向高考主题，主要语言：Java）
1123. [yc-maltazard/NCEE_score_inquiry](https://github.com/yc-maltazard/NCEE_score_inquiry) · ★0 · PHP — 高考成绩查询
1124. [yifandofi-glitch/gaokao718](https://github.com/yifandofi-glitch/gaokao718) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1125. [yinjianerdi/-gaokao-physics](https://github.com/yinjianerdi/-gaokao-physics) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1126. [yipinterested/gaokao_visualization](https://github.com/yipinterested/gaokao_visualization) · ★0 · Jupyter Notebook — （作者未填写描述；仓库名指向高考主题，主要语言：Jupyter Notebook）
1127. [yishi0391-alt/-](https://github.com/yishi0391-alt/-) · ★0 · — — 高考加油
1128. [yixingzhaishui/gaokao_wuli](https://github.com/yixingzhaishui/gaokao_wuli) · ★0 · HTML — 第一版
1129. [yiyanbufa/gaokao-documents](https://github.com/yiyanbufa/gaokao-documents) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1130. [yiyi20071009-dot/gaokao-english](https://github.com/yiyi20071009-dot/gaokao-english) · ★0 · TypeScript — lyj的英语学习
1131. [ykzhujiang/exp1089-gaokao-rebirth-2001](https://github.com/ykzhujiang/exp1089-gaokao-rebirth-2001) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1132. [ykzhujiang/gaokao-rebirth-ep01](https://github.com/ykzhujiang/gaokao-rebirth-ep01) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1133. [ylLin611/gaokao](https://github.com/ylLin611/gaokao) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
1134. [YongYu123/gaokao_final](https://github.com/YongYu123/gaokao_final) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1135. [YongYu123/gaokao_site](https://github.com/YongYu123/gaokao_site) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1136. [yoreverse2423/gaokao](https://github.com/yoreverse2423/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1137. [Youngdazzling/yht-gaokaotaozi](https://github.com/Youngdazzling/yht-gaokaotaozi) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1138. [youxichong/gaokao-wiki](https://github.com/youxichong/gaokao-wiki) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1139. [ysydhdt-sudo/huyuan-geometry-viz](https://github.com/ysydhdt-sudo/huyuan-geometry-viz) · ★0 · HTML — 胡源老师 · 高考数学立体几何3D交互可视化
1140. [yth-dot/gaokao-assistant](https://github.com/yth-dot/gaokao-assistant) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1141. [YTY987654321/beijing-gaokao-m](https://github.com/YTY987654321/beijing-gaokao-m) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1142. [YTY987654321/gaokao-math](https://github.com/YTY987654321/gaokao-math) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1143. [yu-cn-lawyer/yunnan-gaokao-2026](https://github.com/yu-cn-lawyer/yunnan-gaokao-2026) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1144. [Yu-luo18/gaokao-cheer-site](https://github.com/Yu-luo18/gaokao-cheer-site) · ★0 · CSS — 高考加油公网祝福页
1145. [Yu-Rong-hub/gaokao-english](https://github.com/Yu-Rong-hub/gaokao-english) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1146. [yuangy766-bit/HAHAHA](https://github.com/yuangy766-bit/HAHAHA) · ★0 · Python — 中国高考生评估方案
1147. [yuanlin2008/gaokao](https://github.com/yuanlin2008/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1148. [YuansenCheng/Gaokao-Recruitment-Group](https://github.com/YuansenCheng/Gaokao-Recruitment-Group) · ★0 · — — Our group proposed an algorithm which aims to achieve the best satisfaction of all students and to make most students…
1149. [yuanyuan-cute/gaokaobibei](https://github.com/yuanyuan-cute/gaokaobibei) · ★0 · — — 高考必背
1150. [yuanyuan-cute/gaokaosentences](https://github.com/yuanyuan-cute/gaokaosentences) · ★0 · HTML — 长难句翻译
1151. [yueouLi/gaokao-plan](https://github.com/yueouLi/gaokao-plan) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1152. [Yuer6327/Rank-Track](https://github.com/Yuer6327/Rank-Track) · ★0 · TypeScript — Rank Track For 上海高考
1153. [yufenghuang300-boop/gaokao](https://github.com/yufenghuang300-boop/gaokao) · ★0 · HTML — gaokao
1154. [yuhangweihaha/gaokao](https://github.com/yuhangweihaha/gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1155. [yuhangweihaha/gaokao-dome](https://github.com/yuhangweihaha/gaokao-dome) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1156. [yuhefeng121-arch/gaokao-2026](https://github.com/yuhefeng121-arch/gaokao-2026) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1157. [yuhuan1314/english-learning-tool](https://github.com/yuhuan1314/english-learning-tool) · ★0 · HTML — to improve English,especially for gaokao,cet6
1158. [yujunheng1/gaokao-extractor](https://github.com/yujunheng1/gaokao-extractor) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1159. [YuK567/Gaokao-Life-Simulator](https://github.com/YuK567/Gaokao-Life-Simulator) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1160. [Yukinoshita014/gaokaojiayou](https://github.com/Yukinoshita014/gaokaojiayou) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1161. [yumuchuang/gaokao-cheer](https://github.com/yumuchuang/gaokao-cheer) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1162. [yunbujian/gaokao-2026](https://github.com/yunbujian/gaokao-2026) · ★0 · HTML — 树林高考2026直播精华 · 高考去魅
1163. [yunlunmy/gaokao-volunteer-system](https://github.com/yunlunmy/gaokao-volunteer-system) · ★0 · Vue — （作者未填写描述；仓库名指向高考主题，主要语言：Vue）
1164. [yunqiqiliang/gaokao_assistant](https://github.com/yunqiqiliang/gaokao_assistant) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1165. [YuQuankun/gao_kao_qiao](https://github.com/YuQuankun/gao_kao_qiao) · ★0 · Java — 高考桥项目代码
1166. [yusheng266186-beep/beichen-v3-debug](https://github.com/yusheng266186-beep/beichen-v3-debug) · ★0 · HTML — [已归档] 保留北辰 v3 独立调试期间的代码、接口与部署记录。
1167. [yuuuuub/gaokao-volunteer](https://github.com/yuuuuub/gaokao-volunteer) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1168. [YuxinHu918/GAOKAO-SIMULATOR](https://github.com/YuxinHu918/GAOKAO-SIMULATOR) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1169. [yuzi1127/gaokao](https://github.com/yuzi1127/gaokao) · ★0 · — — 高考成绩不理想，基础比较不好，怎么处理
1170. [ywybc/gaokao](https://github.com/ywybc/gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1171. [z731913391-commits/ShanghaiGaokaoSummary](https://github.com/z731913391-commits/ShanghaiGaokaoSummary) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1172. [zengyanxzy-art/gaokao-economics](https://github.com/zengyanxzy-art/gaokao-economics) · ★0 · HTML — 中国高考经济学文献库：经典论文与最新研究，每日核验
1173. [zero01221/GKI](https://github.com/zero01221/GKI) · ★0 · — — 全国范围内高考数据
1174. [zh-ux-art/-](https://github.com/zh-ux-art/-) · ★0 · — — 高考小朋友的福音
1175. [zhan-py/gaokao-english](https://github.com/zhan-py/gaokao-english) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1176. [Zhang21901/gaokao-knowledge-map](https://github.com/Zhang21901/gaokao-knowledge-map) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1177. [ZhangChengX/Gaokao-EN](https://github.com/ZhangChengX/Gaokao-EN) · ★0 · — — Gaokao Articles
1178. [zhanghaha1004/gaokao-quiz](https://github.com/zhanghaha1004/gaokao-quiz) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1179. [zhangjiaming2024/gaokao-stress-quiz](https://github.com/zhangjiaming2024/gaokao-stress-quiz) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1180. [zhanglihao-del/blessing-gaokao](https://github.com/zhanglihao-del/blessing-gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1181. [ZhangMei-rong/gaokao](https://github.com/ZhangMei-rong/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1182. [zhangzekun198/gaokao-data](https://github.com/zhangzekun198/gaokao-data) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1183. [zhangzhitao0103-coder/GaoKao-posters-3-years](https://github.com/zhangzhitao0103-coder/GaoKao-posters-3-years) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1184. [zhaosenlin12-creator/gaokao_design](https://github.com/zhaosenlin12-creator/gaokao_design) · ★0 · HTML — gaokao_design
1185. [zheng1zhi1/redirect_gaokao](https://github.com/zheng1zhi1/redirect_gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1186. [zhongzhou-confession/gaokao-words](https://github.com/zhongzhou-confession/gaokao-words) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1187. [zhoujianli225/gk](https://github.com/zhoujianli225/gk) · ★0 · — — gaokao project
1188. [zhouyibin8/gaokao-workbench](https://github.com/zhouyibin8/gaokao-workbench) · ★0 · TypeScript — （作者未填写描述；仓库名指向高考主题，主要语言：TypeScript）
1189. [zhouzhongyuan/gaokao](https://github.com/zhouzhongyuan/gaokao) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1190. [zhouzixiang1/2026math_gaokao](https://github.com/zhouzixiang1/2026math_gaokao) · ★0 · TeX — （作者未填写描述；仓库名指向高考主题，主要语言：TeX）
1191. [zhubaohe123/gaokao-advisor](https://github.com/zhubaohe123/gaokao-advisor) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1192. [zhx123-0/gaokao-helper](https://github.com/zhx123-0/gaokao-helper) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1193. [zidcn/gaokao_guide](https://github.com/zidcn/gaokao_guide) · ★0 · — — 用户使用说明手册
1194. [zihuilin/zihuilin.github.io](https://github.com/zihuilin/zihuilin.github.io) · ★0 · — — 2025年新高考Ⅰ卷数学逐题拆解
1195. [ziruilin/gaokao](https://github.com/ziruilin/gaokao) · ★0 · CSS — （作者未填写描述；仓库名指向高考主题，主要语言：CSS）
1196. [zitang/gaokao](https://github.com/zitang/gaokao) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1197. [zixuouoscaroliver/gaokao-index-pages](https://github.com/zixuouoscaroliver/gaokao-index-pages) · ★0 · JavaScript — Hosted index.html via GitHub Pages
1198. [zj05409/brain-break-daily](https://github.com/zj05409/brain-break-daily) · ★0 · JavaScript — 脑力日课 ｜ 每天 3 分钟，玩 4 道高考风格趣题
1199. [zkk-xj/gaokao-fireworks](https://github.com/zkk-xj/gaokao-fireworks) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1200. [zlbsxph486/gaokao-knowledge](https://github.com/zlbsxph486/gaokao-knowledge) · ★0 · — — （作者未填写描述；仓库名指向高考主题，主要语言：未标注语言）
1201. [zmx6999/math202005](https://github.com/zmx6999/math202005) · ★0 · — — 2020年新高考全国II数学
1202. [zouhongpeng/Guangdong-Gaokao-Dashboard](https://github.com/zouhongpeng/Guangdong-Gaokao-Dashboard) · ★0 · TypeScript — 广东高考数据看板——分数/位次公开数据查询与可视化
1203. [ZQL05/gaokao](https://github.com/ZQL05/gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1204. [zsz07/gaokao-chat](https://github.com/zsz07/gaokao-chat) · ★0 · Python — gaokao chat assistant
1205. [zty381309501/gaokaomcp](https://github.com/zty381309501/gaokaomcp) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1206. [zunyaner/global-gaokao](https://github.com/zunyaner/global-gaokao) · ★0 · JavaScript — （作者未填写描述；仓库名指向高考主题，主要语言：JavaScript）
1207. [zuozhenpu831-svg/gaokao-chem-15161718](https://github.com/zuozhenpu831-svg/gaokao-chem-15161718) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1208. [zuozhenpu831-svg/gaokao131415](https://github.com/zuozhenpu831-svg/gaokao131415) · ★0 · HTML — （作者未填写描述；仓库名指向高考主题，主要语言：HTML）
1209. [zwy66312/-gti-](https://github.com/zwy66312/-gti-) · ★0 · — — 改编了一个高考英语3500词功能
1210. [zy-Mason/Gaokao-Passage-Helper](https://github.com/zy-Mason/Gaokao-Passage-Helper) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1211. [zyfan1988-lgtm/gaokao-volunteer-planner](https://github.com/zyfan1988-lgtm/gaokao-volunteer-planner) · ★0 · Python — （作者未填写描述；仓库名指向高考主题，主要语言：Python）
1212. [ZYP1564/ncwu-gaokao](https://github.com/ZYP1564/ncwu-gaokao) · ★0 · HTML — NCWU Gaokao Helper
1213. [ZYYZZ/GradeJud](https://github.com/ZYYZZ/GradeJud) · ★0 · Java — 高考成绩判读
1214. [zzbcode/gaokao-score-college](https://github.com/zzbcode/gaokao-score-college) · ★0 · HTML — 输入成绩查询可以上的大学
