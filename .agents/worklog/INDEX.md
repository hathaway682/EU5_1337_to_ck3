# 工作留痕索引（INDEX）

> 说明：本目录（`.agents/worklog/`）受 [AGENTS.md](../../AGENTS.md) `## 工作留痕` 规则约束，已在 `.pxignore` 中排除，不会进入模组打包。

---

## 一、专题系统与关键文件索引

### 1. 原版 / PAM 特殊建筑恢复与地点适配
- **开局恢复原版特殊区域**：[common/on_action/zz_eu5_restore_vanilla_special_districts.txt](../../common/on_action/zz_eu5_restore_vanilla_special_districts.txt)
  - `eu5_restore_vanilla_special_districts_on_game_start`：在省份 `5430`（`buddhas_of_bamian_01_district`）、`5510`（`ark_of_bukhara_01_district`）、`5570`（`shah_i_zinda_01_district`）、`5614`（`imam_reza_shrine_01_district`）、`6007`（`holy_site_great_mosque_of_samarra_01_district`）、`6883` / `6889`（`great_wall_of_gorgan_01_district`）、`8379`（`burkhan_khaldun_01_district`）、`10118`（`hetian_mines_01_district`）补建原版特殊区域。
- **开局恢复拉特兰大殿**：[common/on_action/zz_eu5_restore_lateran_basilica.txt](../../common/on_action/zz_eu5_restore_lateran_basilica.txt)
  - `eu5_restore_lateran_basilica_on_game_start`：需 `has_pam_dlc_trigger = yes` 且 `game_start_date >= 1066.1.1`，为 `title:b_velletri.title_province` 添加 `pam_lateran_basilica_01_district`。
- **原版特殊建筑地点适配**：[common/buildings/zz_eu5_special_building_locations.txt](../../common/buildings/zz_eu5_special_building_locations.txt)
  - `aurelian_walls_01` 等原版特殊建筑在 EU5 地图男爵领上的适配定位（含 `title:b_rome`）。
- **EU5 独有奇观 / 特殊建筑与区域**：
  - [common/districts/zz_eu5_unique_landmarks.txt](../../common/districts/zz_eu5_unique_landmarks.txt)
  - [common/buildings/special_buildings/zz_eu5_unique_landmarks.txt](../../common/buildings/special_buildings/zz_eu5_unique_landmarks.txt)
- **注**：此前曾于工作区根目录生成过 `原版特殊建筑省份对照表.md`，当前工作区根目录未保留该文件。

### 2. 帖木儿入侵与成吉思汗继承人（当前工作区在用文件）
- **CB**：[common/casus_belli_types/zz_eu5_timurid_invasion.txt](../../common/casus_belli_types/zz_eu5_timurid_invasion.txt)（`eu5_timurid_invasion_cb`、`eu5_timurid_empire_breakup_cb`）
- **脚本效果与触发器**：
  - [common/scripted_effects/zz_eu5_timurid_invasion.txt](../../common/scripted_effects/zz_eu5_timurid_invasion.txt)
  - [common/scripted_triggers/zz_eu5_timurid_invasion.txt](../../common/scripted_triggers/zz_eu5_timurid_invasion.txt)
  - [common/scripted_triggers/zz_eu5_timurid_subjects.txt](../../common/scripted_triggers/zz_eu5_timurid_subjects.txt)
- **故事周期 / 触发 / 事件 / 修正**：
  - [common/story_cycles/zz_eu5_timurid_invasion.txt](../../common/story_cycles/zz_eu5_timurid_invasion.txt)
  - [common/on_action/zz_eu5_timurid_invasion.txt](../../common/on_action/zz_eu5_timurid_invasion.txt)（`eu5_timurid_invasion_start`）
  - [events/zz_eu5_timurid_invasion_events.txt](../../events/zz_eu5_timurid_invasion_events.txt)（`eu5_timurid_invasion.0001`、`.0011`、`.0012`、`.0013`、`.1001`、`.1003`、`.1005`、`.2001`、`.2002`）
  - [common/modifiers/zz_eu5_timurid_modifier.txt](../../common/modifiers/zz_eu5_timurid_modifier.txt)（`eu5_scourge_of_central_asia_modifier`）
- **成吉思汗继承人决议联动**：
  - [common/decisions/zz_eu5_genghis_heir_decision.txt](../../common/decisions/zz_eu5_genghis_heir_decision.txt)（`become_greatest_of_khans_decision`，受 `eu5_timurid_not_risen_decision_tt` / `eu5_timurid_invasion_started` 限制）
  - [common/decisions/dlc_decisions/mpo/mpo_decisions.txt](../../common/decisions/dlc_decisions/mpo/mpo_decisions.txt)（`mpo_become_greatest_of_khans_decision`，同上互斥限制）

---

## 二、每日工作记录

- [2026-12-10.md](./2026-12-10.md)：建立工作留痕规范（更新 `AGENTS.md` 并初始化本索引）。
