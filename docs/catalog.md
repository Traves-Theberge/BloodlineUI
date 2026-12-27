# BloodKit 场景索引

共 25 类场景、85 种设计。每一种设计可在原生 Studio 运行，或查看相应 API。

## Navigation

| 场景 | 设计 | API / 变体 | 适用时机 |
|---|---|---|---|
| Primary navigation | Compact destination rail | `bloodkit.route_rail` | when familiar destinations need little permanent space |
| Primary navigation | Destination index | `bloodkit.route_index` | when readable section names help users orient |
| Primary navigation | Mode header | `bloodkit.mode_header` | when views share a work surface |
| Panel layout | Folding sidebar | `bloodkit.folding_sidebar` | when the index must give way to work |
| Panel layout | Context inspector | `bloodkit.context_pane` | when secondary properties belong next to a document |
| Panel layout | Record browser | `bloodkit.record_browser` | when list position should persist during review |
| Document layout | Open-file strip | `bloodkit.document_strip` | when switching among a few documents |
| Document layout | Open-file index | `bloodkit.document_index` | when long filenames benefit from rows |
| Document layout | Comparison workspace | `bloodkit.comparison_workspace` | when two independent selections are visible together |
| Hierarchy and location | Location chain | `bloodkit.location_chain` | when a parent can be reached directly |
| Hierarchy and location | Hierarchy index | `bloodkit.hierarchy_index` | when branches need independent disclosure |
| Hierarchy and location | Level browser | `bloodkit.level_browser` | when space favors one level at a time |
| Commands | Command header | `bloodkit.command_header` | when primary and frequent operations are distinct |
| Commands | Batch commands | `bloodkit.batch_command_bar` | when selection activates contextual actions |
| Commands | Expanded commands | `bloodkit.expandable_commands` | when occasional operations should remain hidden until needed |

## Forms

| 场景 | 设计 | API / 变体 | 适用时机 |
|---|---|---|---|
| Entry | Quick creation | `bloodkit.form_quick` | A single name or value is enough to create an item. |
| Entry | Paired profile fields | `bloodkit.form_pair` | Two related drafts need independent inline validation and a shared commit. |
| Entry | Sequential setup | `bloodkit.form_wizard` | Collect prerequisites step by step before creating a workspace. |
| Entry | Review before commit | `bloodkit.form_review` | Let users check entered details before an explicit commitment. |
| Selection | Mode switch | `bloodkit.form_segments` | Switch rapidly between a few equally ranked presentation modes. |
| Selection | Comparative options | `bloodkit.form_option_list` | Explain the consequences of mutually exclusive options. |
| Selection | Independent selections | `bloodkit.form_checklist` | Toggle several options with a visible count. |
| Selection | Available and included | `bloodkit.form_transfer` | Add or remove multiple items from an explicit selection. |
| Search | Inline live results | `bloodkit.form_live_search` | Search while typing without leaving the current surface. |
| Search | Query with category | `bloodkit.form_scoped_search` | Search several content types while preserving the category. |
| Search | Progressive filters | `bloodkit.form_advanced_search` | Reveal uncommon conditions only when the user needs them. |
| Search | Recent and suggested terms | `bloodkit.form_history_search` | Offer recent queries before typing, matching suggestions afterwards. |
| Values and dates | Bounded quantity | `bloodkit.form_stepper` | Adjust an exact discrete quantity without crossing its limits. |
| Values and dates | Continuous scale and presets | `bloodkit.form_slider_presets` | Combine approximate slider adjustment with exact preset values. |
| Values and dates | Ordered interval | `bloodkit.form_interval` | Set the two independent bounds of a numeric range. |
| Values and dates | Date and time entry | `bloodkit.form_schedule` | Validate a specific civil date and local time before scheduling. |
| Preferences and access | Immediate preferences | `bloodkit.form_preferences` | Update low-risk personal settings immediately. |
| Preferences and access | Permission draft | `bloodkit.form_permissions` | Review security-sensitive permission changes before saving. |
| Preferences and access | Exclusive policy | `bloodkit.form_policy` | Choose a policy, restore its default and save explicitly. |
| Preferences and access | Guarded reset | `bloodkit.form_guarded_setting` | Explain a destructive setting before the final action. |

## Data

| 场景 | 设计 | API / 变体 | 适用时机 |
|---|---|---|---|
| Records | Reading rows | `bloodkit.records · RecordLayout.Readable` | Scan record names with contextual information. |
| Records | Aligned columns | `bloodkit.records · RecordLayout.Columns` | Review the same values across many records. |
| Records | Grouped records | `bloodkit.records · RecordLayout.Sections` | Find items by chronological or categorical grouping. |
| Asset browsing | Asset identity grid | `bloodkit.assets · AssetLayout.Tiles` | Browse file names and formats in a visual grid. |
| Asset browsing | Search result rows | `bloodkit.assets · AssetLayout.Matches` | Compare search matches and their context. |
| Asset browsing | Selected item strip | `bloodkit.assets · AssetLayout.Strip` | Traverse a sequence without losing the selected source. |
| Details and preview | Property sheet | `bloodkit.details · DetailLayout.Facts` | Inspect comparable properties with aligned labels. |
| Details and preview | Expandable properties | `bloodkit.details · DetailLayout.Expand` | Reveal explanation only when requested. |
| Details and preview | Content with inspector | `bloodkit.details · DetailLayout.Preview` | Read application-owned preview alongside metadata. |
| Comparison | Attribute matrix | `bloodkit.compare · CompareLayout.Attributes` | Compare each choice against the same criteria. |
| Comparison | Aligned score bars | `bloodkit.compare · CompareLayout.Scores` | Review exact scores with a shared quantitative scale. |
| Comparison | Progressive alternatives | `bloodkit.compare · CompareLayout.Choices` | Choose an option while exposing only its relevant details. |
| History and charts | Measured bars | `bloodkit.history · HistoryLayout.Bars` | Compare values on one scale. |
| History and charts | Straight-line trend | `bloodkit.history · HistoryLayout.Trend` | Read changes across an ordered sequence of observations. |
| History and charts | Event history | `bloodkit.history · HistoryLayout.Events` | Trace changes along a chronological list. |

## Feedback

| 场景 | 设计 | API / 变体 | 适用时机 |
|---|---|---|---|
| Task status | Completed file count | `bloodkit.task_counter` | Use when a true completed-unit count and total are available. |
| Task status | Response wait | `bloodkit.request_wait` | Use when the external response is pending and a duration cannot be estimated. |
| Task status | Ordered task steps | `bloodkit.task_steps` | Use when a pipeline advances by observable completion of named stages. |
| Task status | Background task tray | `bloodkit.task_tray` | Use for nonblocking tasks whose details are available on demand. |
| Empty and failure | First-use workspace | `bloodkit.empty_start` | Use when creating the first object is the useful next step. |
| Empty and failure | Filter returned nothing | `bloodkit.no_matches` | Use when existing data is hidden by a query or filter. |
| Empty and failure | Recover while retaining data | `bloodkit.refresh_recovery` | Use when refreshing fails but previous results remain usable. |
| Empty and failure | Offline workspace | `bloodkit.connection_strip` | Use when local files can still be used without connectivity. |
| Notification and undo | Quiet acknowledgement | `bloodkit.acknowledgement` | Use for successful, low-risk operations that need no interruption. |
| Notification and undo | Reversible operation | `bloodkit.reversal_strip` | Use when the caller has a defined undo opportunity. |
| Notification and undo | Action required | `bloodkit.action_needed` | Use when a condition must be repaired before continuing. |
| Notification and undo | Notification history | `bloodkit.event_history` | Use when events need a persistently selectable original context. |
| Confirmation and recovery | Local confirmation | `bloodkit.quick_decision` | Use for a small, recoverable interruption in the current task. |
| Confirmation and recovery | Affected items review | `bloodkit.impact_review` | Use before an irreversible operation on a known item list. |
| Confirmation and recovery | Exact typed approval | `bloodkit.phrase_gate` | Use before resetting an important workspace or irreversible scope. |
| Confirmation and recovery | Resolve recoverable versions | `bloodkit.version_resolution` | Use when restoring a draft may supersede an existing version. |
| On-demand information | Adjacent help | `bloodkit.local_help` | Use when a setting needs optional explanation next to its control. |
| On-demand information | Technical detail | `bloodkit.details_toggle` | Use when error diagnostics are optional rather than the main outcome. |
| On-demand information | Finite guidance | `bloodkit.walkthrough` | Use when optional onboarding advances step-by-step with a clear exit. |
| On-demand information | Responsive inspector | `bloodkit.context_inspector` | Use to preserve the object while viewing extra context without a modal. |

## Workflows

| 场景 | 设计 | API / 变体 | 适用时机 |
|---|---|---|---|
| Media and timeline | Clip sequence | `bloodkit.workflow · FlowDesign.Timeline` | when you need to seek through a sequence and inspect the active track |
| Media and timeline | Asset shelf | `bloodkit.workflow · FlowDesign.AssetShelf` | when you need to choose media and see its contextual metadata |
| Media and timeline | Paired comparison | `bloodkit.workflow · FlowDesign.Comparison` | when you need to compare source and delivery with linked transport |
| Queue and batch | Queue monitor | `bloodkit.workflow · FlowDesign.Queue` | when you need to inspect job progress and control queue transport |
| Queue and batch | Batch planning | `bloodkit.workflow · FlowDesign.BatchSelection` | when you need to choose a subset and an output profile before starting |
| Queue and batch | Batch summary | `bloodkit.workflow · FlowDesign.BatchStatus` | when you need to inspect aggregate progress and drill into job status groups |
| AI collaboration | Conversation | `bloodkit.workflow · FlowDesign.Dialogue` | when you need to compose a message against supplied conversation context |
| AI collaboration | Task review | `bloodkit.workflow · FlowDesign.TaskReview` | when you need to inspect delegated steps and decide explicitly |
| AI collaboration | Instruction builder | `bloodkit.workflow · FlowDesign.Brief` | when you need to combine a goal with selected context and scope |
| Code and logs | Run history | `bloodkit.workflow · FlowDesign.Terminal` | when you need to inspect recorded terminal output and request a new command |
| Code and logs | Event log | `bloodkit.workflow · FlowDesign.LogStream` | when you need to filter issues and inspect an event detail |
| Code and logs | Change review | `bloodkit.workflow · FlowDesign.ChangeReview` | when you need to read proposed changes and approve selected files |
| Documents and files | Import verification | `bloodkit.workflow · FlowDesign.ImportList` | when you need to select supported files for import |
| Documents and files | Export form | `bloodkit.workflow · FlowDesign.ExportForm` | when you need to choose format, destination and collision policy |
| Documents and files | Outline editor | `bloodkit.workflow · FlowDesign.OutlineEditor` | when you need to select a document section and enter a correction |
