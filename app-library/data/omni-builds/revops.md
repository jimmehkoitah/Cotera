# Revenue and marketing ops templates

7 templates. Lines marked [EDIT: …] are the ones to change when you copy a template.

## Lead Intake & Routing Checker

Two narrow agents share one flag table. An hourly checker tests each new lead's owner against plain-English territory rules. An on-demand tester tries rule changes on recent leads first. Nothing is reassigned automatically. Library type: Workflow (A07).

| Setting | Lead Intake & Routing Checker: Routing Checker | Lead Intake & Routing Checker: Routing Rule Tester |
| --- | --- | --- |
| Job | Check required fields, match each new lead to an account and owner, and flag wrong or double ownership | Rewrite the current rules in plain English and test a proposed change against recent leads |
| Tools | Query data ([EDIT: leads, accounts, owners and activities topics]); Salesforce connector (get account, list activities), optional; Web search (fill region and size gaps); Create / Write to CSV table (routing_flags); Add input column (Decision) | Query data ([EDIT: leads, accounts and owners topics]; routing_flags; [EDIT: routing rules table, if modeled]); Python (replay leads through both rule sets) |
| LLM settings | Thinking: medium; max steps 30; max duration 15 min | Thinking: high; max steps 25; max duration 15 min |
| Routine | Condition, hourly: "leads were created in [EDIT: Leads] since the last run". Run as Lead Intake & Routing Checker: Routing Checker. Deliver to Slack [EDIT: #revops-routing] | None. Run on demand: "Run Lead Intake & Routing Checker: Routing Rule Tester on this rule change: ..." |

Table routing_flags: checked_at, lead_id, lead_source, account_id, match_method, assigned_owner, proposed_owner, issue (Missing field / Wrong territory / Two owners / No account match), rule_applied, reason, sources, Decision (input column: Approve / Keep current / Fixed).

Instructions, Lead Intake & Routing Checker: Routing Checker:

```markdown
Goal: Check every new lead before a rep works it, and flag wrong or double ownership with the reason.

Inputs: new leads in @[EDIT: Leads topic] created since the last run, with source and assigned owner. Or a date range the person gives, e.g. last month, for a read-only replay.
[EDIT: Territory rules in plain English, one per line, e.g. "Canadian accounts under 500 employees go to the Canada SMB team."]
[EDIT: Required fields, e.g. company, email domain, country, lead source.]
[EDIT: Rep roster: each rep's region, segment and customer type.]

Steps:
1. Pull leads created since the last run.
2. Check required fields. Mark any blank or malformed field.
3. Match each lead to an existing account by email domain, then by company name. Record the match method.
4. Where region or size is missing, search the web for headquarters and employee range. Keep the link and date.
5. Test the assigned owner against the territory rules. Name the rule that applies.
6. For each matched account, check for more than one active owner. List each owner's last activity date there from @Salesforce or the activities topic.
7. Write one row per issue to routing_flags, with a proposed owner and the reason.

Output: rows in routing_flags, plus a short Slack summary: leads checked, flags by issue type, and the [EDIT: five] oldest flags with no Decision.

Rules:
- Every fact carries its source: the record ID and field, or a dated link for public company data.
- If no rule settles the owner, write "No rule fits" and propose nothing. Leave out what you can't source.
- Never reassign a lead or change an owner. People act on the Decision column.
- For a two-owner account, propose one owner and show each rep's activity. [EDIT: The sales manager] confirms.
- No personal emails or phone numbers in the output.
```

Instructions, Lead Intake & Routing Checker: Routing Rule Tester:

```markdown
Goal: Make the routing rules readable, and test a proposed change on recent leads before it goes live.

Inputs: [EDIT: where the current rules live: the routing tool's export as a modeled table, or pasted text].
A proposed rule change, in plain English, from the person running the agent.
[EDIT: Test window, default the last 30 days of leads.]

Steps:
1. Rewrite the current rules in plain English, one rule per line, in the order they fire.
2. List leads in the window where two rules conflict or no rule applies.
3. Use Python to replay the window's leads through the current rules and the proposed rules.
4. Compare: leads that would change owner, accounts that would gain a second owner, and reps whose volume shifts most.
5. Pull past rows from routing_flags that the change would fix or create.

Output: the plain-English rule list. A table of leads that would change owner, with old owner, new owner and the rule responsible. Lead counts per rep before and after.

Rules:
- Each lead cites its record ID. Each rule cites where it came from.
- Mark anything you inferred about the current rules as "inferred". Leave out what you can't source.
- Propose only. The RevOps rule owner approves changes and makes them in the routing tool.
- No personal emails or phone numbers in the output.
```

First test: Run last month's leads read-only. Lead Intake & Routing Checker: Routing Rule Tester rewrites the current rules. Then run Lead Intake & Routing Checker: Routing Checker on demand for that month. It lists every lead that would have gone to a different rep, and every account with two owners. Measure: share of leads reassigned after first routing; time from lead arrival to rep assignment; accounts with more than one owner.

Gaps: Omni has no trigger yet for a new lead or a new file, so the condition routine checks hourly. Leads from spreadsheet uploads get checked only once they land in the warehouse and are modeled.

Status: Ready — modeled leads, accounts and owners plus web search; Salesforce connector optional

## Explainable Lead Score

Two agents share one scoring table. A scorer gives each new lead a score with sourced, plain-English reasons. A monthly reviewer checks which reasons predicted real opportunities. Library type: Agent + dataset (A08).

| Setting | Explainable Lead Score: Lead Scorer | Explainable Lead Score: Score Outcome Review |
| --- | --- | --- |
| Job | Score each new lead against written criteria, list what raised or lowered it, and note missing data | Compare scores and reasons with opportunity outcomes, and propose criteria changes |
| Tools | Query data ([EDIT: leads, contacts and marketing engagement topics]); Web search (company fit and role level); Create / Write to CSV table (lead_scores); Add input column (Rep rating) | Query data (lead_scores; [EDIT: opportunities topic]); Python (opportunity rates by reason) |
| LLM settings | Thinking: medium; max steps 30; max duration 15 min | Thinking: high; max steps 15; max duration 10 min |
| Routine | Condition, hourly: "new leads were created since the last run". Run as Explainable Lead Score: Lead Scorer. No delivery; reps read lead_scores | Schedule, monthly on day [EDIT: 2] at [EDIT: 9:00 AM]. Email to [EDIT: RevOps lead] |

Table lead_scores: scored_at, lead_id, lead_created_at, current_score, agent_score (0-100), reasons_up, reasons_down, sources, missing_data, differs_from_current (Yes / No, with the criterion that explains it), Rep rating (input column: Accurate / Partly / Wrong). Outcomes are joined from the opportunities topic at review time.

Instructions, Explainable Lead Score: Lead Scorer:

```markdown
Goal: Give every new lead a score with plain-English reasons, each traced to its source.

Inputs: new leads in @[EDIT: Leads topic] since the last run, with the current score. Or a date range the person gives, for a backfill.
[EDIT: Scoring criteria in plain English with points, e.g. "Company fit: 200 to 5,000 employees in software, +25."]
[EDIT: Roles we sell to, and roles we don't.]
[EDIT: Engagement signals that count, e.g. a pricing page visit in the last 14 days.]

Steps:
1. Pull each lead's company, title, country and engagement events.
2. Where company size, industry or role level is blank, find it on the web. Keep the link and date.
3. Score each criterion. Record the points and the fact behind them.
4. List missing data that would move the score by more than [EDIT: 10] points.
5. Compare with the current score. If they differ by more than [EDIT: 20] points, name the criterion that explains it.
6. Write one row per lead to lead_scores.

Output: one row per lead. Each reason is one short line, e.g. "+20 VP Finance title (CRM title field, updated <date>)".

Rules:
- Every reason names its source: the field and record, or a dated link.
- Leave out any reason you can't source; list it under missing data instead.
- Don't change the score field in the CRM. The table is advisory until sales and marketing leaders approve the criteria.
- No personal emails or phone numbers in the output.
```

Instructions, Explainable Lead Score: Score Outcome Review:

```markdown
Goal: Show RevOps which score reasons predicted real opportunities.

Inputs: lead_scores rows for leads created more than [EDIT: 30] days ago; @[EDIT: Opportunities topic], linked by lead or contact.

Steps:
1. Join each scored lead to any opportunity created within [EDIT: 90] days of the lead's creation date.
2. Use Python to compute the opportunity rate of the top [EDIT: 20%] by agent score and by current score.
3. For each reason, compute the opportunity rate of leads that carried it, with the count.
4. Summarize Rep rating: the share of reasons marked Accurate.
5. Propose up to [EDIT: three] criteria changes, each with its evidence.

Output: a one-page email: the two top-tier opportunity rates side by side, a table of reasons with counts and rates, rep ratings, and proposed changes.

Rules:
- Every number cites the table and date range it came from.
- Flag any reason carried by fewer than [EDIT: 30] leads as too small to judge.
- Proposals only. Sales and marketing leaders approve criteria changes.
- No personal emails or phone numbers in the output.
```

First test: Run Explainable Lead Score: Lead Scorer on demand over last quarter's leads before scoring any live ones. Then run Explainable Lead Score: Score Outcome Review to compare which ranking better matched leads that became opportunities. Measure: opportunity rate of top-ranked leads against the current score; share of reasons reps rate as accurate.

See also: ICP Fit & Shared Target List (A03); take the company-fit criteria from its agreed icp_criteria rows so leads and target accounts share one definition. Buyer Readiness Signals (A05) for account-level signals and a daily rep shortlist.

Gaps: The agent doesn't write its score or reasons into the CRM; reps read them in lead_scores or a dashboard. With an hourly check, a new lead can wait up to an hour for its score.

Status: Ready — modeled leads, engagement and opportunities plus web search

## CRM Data Quality Queue

Two narrow agents share one review table: a nightly finder queues duplicates and bad fields, and a weekly summarizer ranks where the errors come from. Nothing merges automatically. Library type: Workflow + dataset (A33).

| Setting | CRM Data Quality Queue: DQ Finder | CRM Data Quality Queue: DQ Source Summary |
| --- | --- | --- |
| Job | Queue likely duplicates and blank or inconsistent fields | Rank error sources and propose a prevention rule for each |
| Tools | Query data ([EDIT: CRM accounts and contacts topics]; dq_queue); Web search (settle domain conflicts); Create / Write to CSV table (dq_queue); Add input column (Decision) | Query data (dq_queue) |
| LLM settings | Thinking: medium; max steps 30; max duration 20 min | Thinking: high; max steps 10; max duration 5 min |
| Routine | Schedule, daily [EDIT: 2:00 AM], no delivery | Schedule, Fridays [EDIT: 9:00 AM], email to [EDIT: RevOps lead] |

Table dq_queue: found_on, group_id, record_ids, issue (Duplicate / Blank field / Inconsistent), confidence, reason, proposed_fix, source_tag, Decision (input column: Approve / Reject / Fixed).

Instructions, CRM Data Quality Queue: DQ Finder:

```markdown
Goal: Each night, put likely duplicate and bad CRM records in the dq_queue table with a reason and a proposed fix.

Inputs: account and contact records in @[EDIT: CRM accounts and contacts topics] created or changed in the last [EDIT: 7] days, compared against all records.
On the first run, or when asked for a full report, compare all records.
[EDIT: Required fields: <list>. Survivor rule: <most activity / oldest / most complete>.]
[EDIT: Source field: <lead source, created-by user, import batch>.]

Steps:
1. Compare records on domain, normalized name, email and address.
2. Group likely duplicates with a confidence (High, Medium, Low) and the matching fields as the reason.
3. Where records for one company show different domains, search the web for its public domain. Keep the link and date.
4. Check required fields; flag blanks and inconsistent values (state spellings, country codes, mixed formats).
5. Propose a surviving record or a fix, and tag the import, form or sync that created the record.
6. Write new groups to dq_queue. Skip any group already in the table.

Output: new rows in dq_queue, one per duplicate group or field issue.
For a full report, also return the top [EDIT: 200] duplicate groups, ranked by confidence, then by record count.

Rules:
- Every flag cites its record IDs and the matching or failing fields. A domain settled from the web carries a dated link.
- Leave out what you can't source. If no source tag is recorded, write "Unknown source".
- Never merge, edit or delete a CRM record. An ops owner approves each fix in the Decision column.
- Low-confidence matches go in the table marked Low, never as a proposed merge.
- No personal emails or phone numbers in the output.
```

Instructions, CRM Data Quality Queue: DQ Source Summary:

```markdown
Goal: Each Friday, tell RevOps which sources created the most bad records this week and how to stop them.

Inputs: dq_queue rows found this week, and last week's rows with their Decision.

Steps:
1. Read this week's dq_queue rows.
2. Count rows by source_tag and issue; rank sources by count.
3. For the top [EDIT: 5] sources, propose one prevention rule each (a required field, a form validation, a sync mapping).
4. Report approvals and rejections on last week's proposals.

Output: a ranked table of sources, then one prevention rule per source, then last week's approval rate.

Rules:
- Every count cites dq_queue and its date range.
- Propose rules only. The systems admin confirms them, and each import, form or sync owner applies the fix.
- No personal emails or phone numbers in the output.
```

First test: a read-only report of the top 200 duplicate groups and their sources, with a sample checked by hand. Measure: duplicates found and resolved per week; manual cleanup hours before and after the prevention rules.

See also: Record Reconciler (A35) when the problem is two systems disagreeing on a value, not bad records inside the CRM. Contact Data Freshness (A01) to check whether a contact's title, employer, email or phone is still current.

Gaps: CRM records must be modeled in Omni for record-by-record comparison; import, form and sync history may not be in the warehouse.

Status: Ready — CRM accounts and contacts modeled in Omni plus web search

## Lead Source & Data Vendor ROI

One agent builds a monthly table of every lead source and data vendor: cost, new records, overlap, pipeline and customers. Leaders use it for budget and renewal decisions. Library type: Dataset (A34).

| Setting | Value |
| --- | --- |
| Name | Lead Source & Data Vendor ROI |
| Description | Cost, records new to the CRM, overlap, pipeline and customers for each lead source and data vendor |
| Tools | Query data ([EDIT: leads, contacts, meetings and opportunities topics]; [EDIT: vendor spend table from finance]; [EDIT: vendor export tables]); Python (overlap matching); Create / Write to CSV table (source_roi) |
| LLM settings | Thinking: medium; max steps 30; max duration 20 min |
| Run it | "Run Lead Source & Data Vendor ROI", or before a renewal, "Run Lead Source & Data Vendor ROI for [vendor]" |
| Routine | Schedule, monthly on day [EDIT: 3] at [EDIT: 8:00 AM], Run as Lead Source & Data Vendor ROI. Email to [EDIT: RevOps or Marketing Ops owner and the finance contact] |
| First test | Last year's closed deals traced to their lead sources, plus two contact databases checked against the CRM for overlap, reviewed with finance before any renewal |
| Measure | Share of lead source spend tied to known pipeline and customers; overlapping data spend found before renewal |

Table source_roi: month, source_or_vendor, type (Lead source / Data vendor), paying_team, spend, renewal_date, records_added, records_new_to_crm, overlap_with_crm_pct, overlap_with_other_vendors_pct, meetings, opportunities, pipeline_amount, closed_won_count, closed_won_amount, unclear_source_leads.

Instructions:

```markdown
Goal: Show what each lead source and data vendor costs and what it actually brought in, so budget calls rest on evidence.

Inputs: @[EDIT: vendor spend table from finance: vendor or source, paying team, monthly cost, renewal date].
@[EDIT: Leads, Contacts, Meetings and Opportunities topics], with the lead source field [EDIT: field name].
@[EDIT: one export or sample table per data vendor].

Steps:
1. Load spend per source and vendor for the period, with the paying team.
2. Use Python to match each vendor's contacts to CRM contacts and to the other vendors on [EDIT: email domain plus name, then profile URL].
3. Count records each vendor added that weren't already in the CRM.
4. Trace leads by recorded source to meetings, opportunities and closed-won deals.
5. Flag leads whose source is blank, "Other" or not on the source list.
6. Write one row per source or vendor to source_roi.

Output: source_roi rows, plus an email with:
- The top [EDIT: 5] and bottom [EDIT: 5] sources by closed-won amount per dollar of spend
- Vendors renewing in the next [EDIT: 90] days, with overlap and unique records
- Vendor pairs that overlap more than [EDIT: 40%]
- The count of leads with an unclear source

Rules:
- Every number cites its table and date range. Spend cites the finance table, never an estimate.
- If a vendor has no spend data, write "No spend data" and leave its return blank.
- Don't contact vendors or edit source fields. Recommend; leaders decide.
- Report counts only. No personal emails or phone numbers in the output.
```

Gaps: Spend and vendor exports must be loaded as tables; the agent can't pull them from finance systems or vendor portals. Attribution follows the recorded source field, so leads with a blank source stay unattributed.

Status: Ready — modeled leads, contacts, meetings and opportunities; finance spend and vendor exports must be loaded as tables first

## Record Reconciler

Two agents share a case table. A reconciler lines up each system's version of a disputed number, record or payment and explains the gap. A weekly keeper turns owner-confirmed answers into a trusted-source list. Nothing is corrected automatically. Library type: Workflow + dataset (A35).

| Setting | Record Reconciler: Reconciler | Record Reconciler: Trusted Source Keeper |
| --- | --- | --- |
| Job | Compare a disputed item across systems field by field, name the likely cause and show the likely current value | Add owner-confirmed answers to the trusted-source list and report open cases |
| Tools | Query data ([EDIT: CRM, billing, finance report and payments topics]; [EDIT: field history topic]; trusted_sources); Salesforce connector (get record), optional; Python (field comparisons); Create / Write to CSV table (recon_cases); Add input column (Owner decision); Add input column (Decision date) | Query data (recon_cases; trusted_sources); Create / Write to CSV table (trusted_sources) |
| LLM settings | Thinking: high; max steps 30; max duration 15 min | Thinking: medium; max steps 15; max duration 10 min |
| Routine | Schedule, daily [EDIT: 6:00 AM], Run as Record Reconciler: Reconciler, checks the watched list, no delivery. Also on demand: "Run Record Reconciler: Reconciler on last quarter's closed revenue" | Schedule, Fridays [EDIT: 10:00 AM]. Email to [EDIT: RevOps or Business Systems owner] |

Table recon_cases: opened_on, case_id, item (Metric / Record / Payment), systems_compared, field, value_by_system, last_changed_by_system (time and user or sync), likely_cause (Definition / Timing / Filter / Entry error / Missing record / Unknown), likely_current_value, unknowns, Owner decision (input column: Confirmed / Corrected / Rejected), Decision date (input column).

Table trusted_sources: number_or_field, trusted_system, definition, decided_by_role, decided_on, case_id.

Instructions, Record Reconciler: Reconciler:

```markdown
Goal: Explain why systems disagree on a number, record or payment, and show which value looks current.

Inputs: a disputed item from the person running the agent, or the watched list.
[EDIT: Metrics and fields to check daily, e.g. closed revenue by quarter, account owner, plan tier.]
[EDIT: Written metric definitions, or where they live.]
[EDIT: Which topics hold each system's records and change history.]

Steps:
1. Check trusted_sources. If the item is already settled, cite that answer and stop.
2. Pull the item from each system's topic. For a metric, also pull the filters and date logic each system uses.
3. Compare field by field. For a metric, split the gap into definition, date range, filter and missing-record parts.
4. For each differing field, find the last change time and the user or sync that made it.
5. Name the likely cause and the likely current value. Say what is still unknown.
6. Write one row per item to recon_cases.

Output: a side-by-side table per item, plus a three-line explanation the owner can accept or reject.

Rules:
- Every value cites its system, record ID and last-changed time.
- If change history isn't available, say so. Don't guess who changed a value. Leave out what you can't source.
- Never correct a record. The metric or system owner decides in the Owner decision column and enters the Decision date.
- Payment cases go to [EDIT: finance or payment operations] for review.
- No personal emails, phone numbers or card details in the output.
```

Instructions, Record Reconciler: Trusted Source Keeper:

```markdown
Goal: Keep one list of which system and definition to trust for each number and field.

Inputs: recon_cases rows with an Owner decision whose case_id is not yet in trusted_sources; trusted_sources.

Steps:
1. For each Confirmed or Corrected case, add or update the trusted_sources entry with the trusted system and definition.
2. Flag any new answer that conflicts with an existing entry.
3. List cases open longer than [EDIT: 5] business days, oldest first.
4. Compute days from opened_on to Decision date for closed cases.

Output: an email with new entries, conflicts, open cases and the median days to an agreed answer.

Rules:
- Only owner-decided cases enter the list. Each entry cites its case ID and decision date.
- Leave out anything without a case behind it.
- Don't change records in any source system.
- No personal emails or phone numbers in the output.
```

First test: One disputed metric, such as last quarter's closed revenue, reconciled across two systems, plus 20 recent mismatched records or payments. Each owner checks the explanation. Measure: time from spotting a mismatch to an agreed answer; share of explanations the system owner confirms as correct.

See also: CRM Data Quality Queue (A33) for duplicates and blank or inconsistent fields inside the CRM. Cross-Tool Sync (A36), which can read trusted_sources to decide which direction to sync a field.

Gaps: The agent sees only systems that are modeled or reachable by a connector; billing and payment data usually need modeling first. Who changed a value is known only where field history is modeled.

Status: Ready — each system's records and field history modeled in Omni; Salesforce connector optional

## Cross-Tool Sync

Two agents share a proposal table. A drafter turns changes in a source tool into proposed updates for a destination tool. A weekly reviewer shows which fields are ready for automatic sync. People apply every update in version one. Library type: Workflow (A36).

| Setting | Cross-Tool Sync: Sync Drafter | Cross-Tool Sync: Sync Field Review |
| --- | --- | --- |
| Job | Draft before-and-after updates for each source change and flag conflicts | Rank fields by how often their proposals were approved unchanged |
| Tools | Query data ([EDIT: source topic, e.g. CRM opportunities]; [EDIT: destination topic, e.g. onboarding tracker]); [EDIT: destination connector, read actions only, e.g. Notion connector (get page) or Zendesk connector (get ticket), optional when the destination is modeled]; Create / Write to CSV table (sync_proposals); Add input column (Decision); Add input column (Applied) | Query data (sync_proposals) |
| LLM settings | Thinking: medium; max steps 25; max duration 10 min | Thinking: medium; max steps 10; max duration 5 min |
| Routine | Condition, hourly: "[EDIT: an opportunity moved to Closed Won] since the last run". Run as Cross-Tool Sync: Sync Drafter. Deliver to Slack [EDIT: approvers' channel] | Schedule, Mondays [EDIT: 9:00 AM]. Email to [EDIT: RevOps or Business Systems owner] |

Table sync_proposals: proposed_at, source_record_id, change, destination_record_id, field, current_value, proposed_value, destination_last_updated, conflict (Yes / No), Decision (input column: Approve / Edit / Reject), Applied (input column: Yes / No).

Instructions, Cross-Tool Sync: Sync Drafter:

```markdown
Goal: Draft the destination update people now paste by hand, so they approve it instead of retyping it.

Inputs: changes in @[EDIT: source topic] since the last run, e.g. deals closed or tickets escalated.
[EDIT: Field mapping approved by the owner, one per line: source field -> destination field.]
[EDIT: How to find the matching destination record, e.g. by account ID.]

Steps:
1. Pull source records that changed since the last run, with the changed fields.
2. Find the matching destination record. If none exists, propose a new record and mark it "new".
3. Map each changed field with the approved mapping. Skip fields not in the mapping.
4. Read the destination's current value and last-updated time.
5. If the destination value is newer than the source change, mark a conflict and propose nothing for that field.
6. Write one row per field to sync_proposals.

Output: rows in sync_proposals, plus a Slack note: proposals waiting, conflicts, and a link to the table.

Rules:
- Each proposal cites the source record ID and change time.
- Use only the approved mapping. Never guess a destination field. Leave out what you can't source.
- Never write to the destination tool. A person applies approved rows and marks Applied.
- No personal emails or phone numbers in the Slack note.
```

Instructions, Cross-Tool Sync: Sync Field Review:

```markdown
Goal: Show which fields are safe to propose for automatic sync, based on how people decided.

Inputs: sync_proposals for the last [EDIT: 4] weeks.

Steps:
1. For each field, count proposals, approved unchanged, edited, rejected and conflicts.
2. List fields approved unchanged at least [EDIT: 95%] of the time over at least [EDIT: 30] proposals.
3. List the most common edits people made, with record IDs as examples.
4. Estimate hours saved: applied proposals times [EDIT: 2] minutes per manual paste.

Output: an email table by field, with fields ready to propose for automatic sync at the top.

Rules:
- Every count cites the table and date range.
- Recommend only. System admins sign off on write access before any automatic sync.
- No personal emails or phone numbers in the output.
```

First test: One copy-paste task, such as closed deals into the onboarding tracker, runs for two weeks as proposals only. Compare them with what people pasted by hand. Measure: hours spent copying data between tools, before and after; share of proposed updates approved unchanged.

See also: Record Reconciler (A35) for disputes where both tools already hold different values; read its trusted_sources table before proposing a direction for a conflicted field.

Gaps: Omni has no "record changed" trigger yet, so the condition routine checks modeled data hourly. Applying approved updates needs a connector with write access, which version one doesn't use.

Status: Ready — source and destination modeled in Omni; applying updates later needs a write-capable connector to [EDIT: destination tool]

## Integration Health Monitor

Two agents write to one health log. An hourly check flags missed, failed or low-volume runs. A daily watch compares fields with the last working snapshot and reads vendor release notes. Nothing is repaired automatically. Library type: Workflow (A37).

| Setting | Integration Health Monitor: Run Health Check | Integration Health Monitor: Field Change Watch |
| --- | --- | --- |
| Job | Flag missed runs, errors and unusual record counts per automation | Spot field and setting changes, wrong-field values and vendor releases, tied to the automations they affect |
| Tools | Query data ([EDIT: automation run logs topic]; health_log) or Custom connector to [EDIT: automation or integration tool]; Create / Write to CSV table (health_log) | Query data ([EDIT: field definitions and synced records topics]; field_snapshots; health_log) or Custom connector to [EDIT: automation or integration tool] (read field definitions); Web search (vendor release notes and changelogs); Python (snapshot comparison); Create / Write to CSV table (field_snapshots, health_log) |
| LLM settings | Thinking: low; max steps 15; max duration 5 min | Thinking: medium; max steps 30; max duration 15 min |
| Routine | Condition, hourly: "an automation in [EDIT: run log] failed, missed its expected run, or moved under [EDIT: 50%] of its usual records". Run as Integration Health Monitor: Run Health Check. Deliver to Slack [EDIT: #automation-alerts]. The condition needs the run log modeled; with a custom connector only, use an hourly schedule instead | Schedule, daily [EDIT: 7:00 AM], Run as Integration Health Monitor: Field Change Watch, Slack [EDIT: #automation-alerts]. A second routine, Mondays [EDIT: 9:00 AM], asks for the weekly summary and emails [EDIT: RevOps lead] |

Table health_log: detected_at, automation, owner, check (Missed run / Error / Low volume / Field changed / Wrong-field value / Vendor release), detail, started_at, records_affected, evidence, Status (input column: Acknowledged / Fixed / False alarm).

Table field_snapshots: snapshot_on, tool, object, field, field_type, options.

Instructions, Integration Health Monitor: Run Health Check:

```markdown
Goal: Tell each automation's owner quickly when a run is missing, fails or moves far fewer records than usual.

Inputs: @[EDIT: run log topic] for the last [EDIT: 24] hours.
[EDIT: Automation list: name, owner, expected schedule, normal record count range.]

Steps:
1. For each automation, compare actual runs with its expected schedule.
2. List errors with the first error time and message.
3. Compare record counts with the normal range. Flag runs below [EDIT: 50%] or above [EDIT: 200%] of it.
4. Check health_log so an issue already reported isn't sent again unless it got worse.
5. Write new issues to health_log.

Output: one Slack message, one line per issue: automation, owner, what happened, since when, records affected, evidence.

Rules:
- Every alert cites the run ID or log line and its time. Leave out what you can't source.
- Name the owner from the automation list. If none is listed, write "No owner listed".
- Never rerun, pause or edit an automation.
- No personal emails or phone numbers in the alert.
```

Instructions, Integration Health Monitor: Field Change Watch:

```markdown
Goal: Catch tool changes that break automations, and tie each change to the automation it affects.

Inputs: @[EDIT: field definitions topic] for each connected tool; field_snapshots; @[EDIT: synced records topic].
[EDIT: Vendors to watch, with their release notes or changelog pages.]
[EDIT: Automation list with the objects and fields each one reads or writes.]

Steps:
1. Compare today's field definitions with field_snapshots. List renamed, removed and retyped fields and changed options.
2. Sample [EDIT: 50] records per automation synced since the last run. Flag values in the wrong field and blanks where data used to arrive.
3. Search vendors' release notes and changelogs for changes in the last [EDIT: 7] days.
4. Match each change to the automations that use that field or tool.
5. When no issue was found for a tool, save today's definitions to field_snapshots as the last working snapshot.
6. Write issues to health_log.

Output: a Slack message with each change, the automations it likely affects, when it started and sample record IDs.
When asked for the weekly summary: issues from health_log for the last 7 days by automation and type, time to Acknowledged, and repeat problems.

Rules:
- Every change cites its snapshot date, record IDs or a dated release-note link.
- Write "likely cause" unless the evidence proves it. Leave out what you can't source.
- Never edit mappings, fields or automations.
- No personal emails or phone numbers in the output.
```

First test: Watch the five automations the team relies on most for two weeks, with alerts to one channel. Compare the alerts with problems people reported themselves. Measure: time from a failure to its owner knowing; share of failures caught before a user reported them.

Gaps: Run logs and field definitions must be modeled or reachable by a custom connector. Most automation tools don't send them to the warehouse by default. One destination per routine means alerts go to one channel and name the owner, rather than reaching each owner directly.

Status: Needs connector — custom connector to [EDIT: automation or integration tool] for run logs and field definitions, unless they are already modeled

