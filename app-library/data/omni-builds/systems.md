# Systems and AI templates

10 templates. Lines marked [EDIT: …] are the ones to change when you copy a template.

## Automation Registry & Owner Check

Two narrow agents share one registry table. A weekly scan flags automations without an owner; a weekly review shows owners what is due. Library type: Workflow + dataset (A38).

| Setting | Automation Registry & Owner Check: Registry Scan | Automation Registry & Owner Check: Owner Review |
| --- | --- | --- |
| Job | List automations and AI workflows, propose an owner from creator and edit history, flag gaps and leavers | Show each owner the automations due for review, with recent outputs next to the recorded purpose |
| Tools | Custom connector to [EDIT: the first tool to register] (list automations, run history, edit log); Query data ([EDIT: staff directory topic]); Create / Write to CSV table (automation_registry); Add input column (Confirmed owner), (Backup), (Purpose), (Review date), (Review decision) | Query data (automation_registry); Custom connector to [EDIT: the same tool] (recent runs and outputs) |
| LLM settings | Thinking: medium; max steps 30; max duration 15 min | Thinking: medium; max steps 20; max duration 10 min |
| Routine | Schedule, Mondays [EDIT: 7:00 AM], email to [EDIT: team leads group] | Schedule, Mondays [EDIT: 9:00 AM], email to [EDIT: automation owners group]. Personalized routine so each owner gets their own list. |

Table automation_registry: scanned_on, tool, automation_id, automation_name, reads, writes, creator, last_edited_by, last_edited_on, last_run_on, proposed_owner, owner_basis, flag (No owner / No purpose / No review date / Owner left / None), source, Confirmed owner, Backup, Purpose, Review date, Review decision (input columns; decision is Confirmed / Updated / Retired).

Instructions, Automation Registry & Owner Check: Registry Scan:

```markdown
Goal: Keep one registry of every automation and AI workflow, each with a confirmed owner, backup, purpose and review date.

Inputs: the automation list, run history and edit log from @Custom connector to [EDIT: the first tool to register]. Active and departed staff from @Query data ([EDIT: staff directory topic]).
[EDIT: The tool to scan first. Add one tool at a time.]
[EDIT: Default review interval, e.g. every 90 days.]

Steps:
1. List every automation and AI workflow in the tool, with creator, last edit, last run, and what it reads and writes.
2. Match each to its automation_registry row by tool and automation ID. Add new ones as new rows. Never add a duplicate.
3. Propose an owner: the most recent editor still on staff, else the creator. Record the basis.
4. Check each confirmed owner and backup against the staff directory. Mark anyone who has left.
5. Flag rows with no confirmed owner, no purpose, no review date, or an owner who has left.
6. Write the rows to automation_registry. Keep every value people entered in the input columns.

Output: a short email for team leads:
- New automations found this week, with proposed owner and basis
- Flagged rows by flag type, oldest first
- Owners who have left, with each automation they own

Rules:
- Every fact carries its source: the tool's record ID or the directory entry, and the date read.
- Leave a field blank when the tool doesn't show it. Never propose an owner without creator or edit history.
- The agent proposes owners. Only people fill the input columns.
- Read only. Never change, pause or delete an automation.
- No personal emails or phone numbers in the output.
```

Instructions, Automation Registry & Owner Check: Owner Review:

```markdown
Goal: Help each owner decide, on the review date, whether each automation still does the right job.

Inputs: automation_registry rows whose Review date is today or earlier [EDIT: or within the next 7 days] and whose Review decision is blank.

Steps:
1. Pull the due rows for the owner this routine runs as.
2. For each row, pull up to [EDIT: 5] recent runs and their outputs from the tool.
3. Set the recorded purpose next to the recent outputs. Note failed runs and outputs outside the purpose.
4. Suggest one decision with a one-line reason: confirm, update or retire.

Output, one section per automation:
- Name, purpose, last run date
- Sample outputs, each with its run ID and date
- Failures since the last review
- Suggested decision and reason
End with: "Mark your decision in the Review decision column of automation_registry."
Rows more than [EDIT: 14] days past their review date go in a "Past due" list at the top.

Rules:
- Every output and failure cites its run ID and date.
- Suggest only. The owner decides and fills the column.
- Never pause, edit or retire the automation yourself.
- No personal emails or phone numbers in the output.
```

First test: scan one tool, have team leads confirm an owner for every row, and count rows still flagged. Measure: share of automations with a confirmed, current owner; share of scheduled reviews done on time.

Gaps: no catalog connector lists automations, so each tool needs a custom connector or its automation list modeled. A new workflow can't be stopped at launch; the weekly scan flags it within a week.

Status: Needs connector — custom connector to each tool that holds automations, plus the staff directory modeled

## Tool & Workflow Overlap Audit

One agent rebuilds a tool and automation inventory each quarter, groups items doing the same job, and shows cost, use and dependencies. Owners decide. Library type: Dataset (A39).

| Setting | Value |
| --- | --- |
| Name | Tool & Workflow Overlap Audit |
| Description | One inventory of tools and automations, grouped by the job they do, with cost, seats, active users and what depends on each |
| Tools | Query data ([EDIT: software spend topic] for contracts, cost, renewal dates); Query data ([EDIT: sign-in topic] for seats and active users) or Custom connector to [EDIT: your single sign-on provider]; Query data (automation_registry, from Automation Registry & Owner Check, A38); Python (grouping and totals); Create / Write to CSV table (tool_inventory); Add input column (Decision) |
| LLM settings | Thinking: high; max steps 30; max duration 20 min |
| Run it | "Run the Overlap Audit for [EDIT: sales and marketing]" |
| Routine | Schedule, quarterly [EDIT: first Monday of Jan, Apr, Jul and Oct, 8:00 AM], email to [EDIT: Business Systems lead]. Second routine: Condition mode, checked weekly, prompt "Renewal run", runs when a tool in the spend topic renews within [EDIT: 60] days; email to [EDIT: finance reviewer]. |
| First test | Audit one function's tools and automations; each tool owner checks their rows before any decision |
| Measure | Overlapping tools and duplicate automations found; spend reviewed with usage evidence before each renewal |

Table tool_inventory: audited_on, item, item_type (Tool / Automation), function, job_group, owner, annual_cost, renewal_date, paid_seats, active_users_[EDIT: 90]d, runs_last_[EDIT: 90]d, depends_on, breaks_if_removed, time_saved, time_saved_basis (Owner estimate / Measured), sources, Decision (input column: Keep / Merge / Cancel / Check with owner).

Instructions:

```markdown
Goal: Show which tools and automations do the same job, with the cost, use and dependency evidence owners need to decide.

Inputs: contracts, cost and renewal dates from @Query data ([EDIT: software spend topic]).
Paid seats and sign-ins from @Query data ([EDIT: sign-in topic]).
Automations and owners from @Query data (automation_registry).
[EDIT: The function to audit first, e.g. sales and marketing.]
[EDIT: Active user means at least one sign-in in the last 90 days.]

Steps:
1. List every tool in scope with owner, annual cost, renewal date, paid seats and active users.
2. Add every automation in scope from automation_registry, with owner, tool and runs in the last [EDIT: 90] days.
3. Group tools and automations by the job they do, such as enriching new leads. One item can sit in one group only.
4. For each item, list what depends on it and what would break if it were removed.
5. Record time saved only where an owner gave a number. Label it "Owner estimate" unless it was measured.
6. If the prompt says "Renewal run", put tools renewing within [EDIT: 60] days first.
7. Write the rows to tool_inventory. Keep any Decision already entered.

Output: an email with
- Groups with two or more items doing the same job, largest spend first
- Tools where paid seats exceed active users by more than [EDIT: 20%]
- Upcoming renewals with usage evidence
- Items with no owner, for [EDIT: Business Systems lead] to assign before any decision

Rules:
- Every number carries its source: the spend record, sign-in report or registry row, and its date.
- Leave out cost or usage that can't be sourced; mark the cell "No data".
- Never label time saved as measured unless a measurement exists.
- Propose only. Owners decide what to keep, merge or cancel; the agent never cancels or changes anything.
- No personal emails or phone numbers in the output.
```

Gaps: grouping by job is a judgment call, so each tool owner checks their rows before any decision. Automation rows need the Automation Registry & Owner Check table (A38) or automation lists modeled in Omni. Seat and sign-in data needs single sign-on or admin-console data, modeled or through a custom connector.

Status: Ready — spend and sign-in data modeled in Omni, automations from the Automation Registry table; single sign-on connector optional

## AI Spend Monitor

Two narrow agents share one alerts table. A daily check explains each AI cost jump within a day of its start. A weekly summary goes to finance. Library type: Workflow + dataset (A40).

| Setting | AI Spend Monitor: Daily Spend Check | AI Spend Monitor: Weekly Spend Summary |
| --- | --- | --- |
| Job | Tie a spend jump to its workflow, team and model, and name the likely driver | Summarize the week's AI spend by workflow, team and model against budget |
| Tools | Query data ([EDIT: AI usage topic] with provider billing and agent run logs); Query data ([EDIT: team budgets topic]); Python (normal ranges); Create / Write to CSV table (ai_spend_alerts); Add input column (Owner note) | Query data ([EDIT: AI usage topic], [EDIT: team budgets topic], ai_spend_alerts) |
| LLM settings | Thinking: medium; max steps 25; max duration 10 min | Thinking: medium; max steps 15; max duration 10 min |
| Routine | Condition mode, checked daily [EDIT: 8:00 AM]. It runs when a workflow's spend yesterday tops [EDIT: 1.5x] its [EDIT: 28]-day daily average, or a team passes [EDIT: 80%] of its monthly budget. Deliver to Slack [EDIT: #ai-spend channel]. | Schedule, Mondays [EDIT: 9:00 AM], email to [EDIT: finance and Business Systems group] |

Table ai_spend_alerts: alert_on, scope (Workflow / Team / Model), name, owner, spend_day, normal_low, normal_high, budget_used_pct, likely_driver (More runs / Longer inputs / Model change / New workflow / Unknown), driver_status (Shown in run logs / Unconfirmed), evidence, Owner note (input column).

Instructions, AI Spend Monitor: Daily Spend Check:

```markdown
Goal: When AI spend moves outside its normal range, tell the owner what drove it within a day.

Inputs: daily usage and cost by provider, and agent run logs with workflow, model and volume, from @Query data ([EDIT: AI usage topic]). Budgets from @Query data ([EDIT: team budgets topic]).
[EDIT: Normal range means within 1.5x of the 28-day daily average.]
[EDIT: Owner of each workflow, or the topic field that holds it.]

Steps:
1. Assign yesterday's spend to a workflow, team and model using the run logs. Put spend with no match under "Unassigned".
2. Compare each workflow, team and model with its normal range and budget.
3. For each one outside range, compare runs, input length and model with the prior [EDIT: 28] days.
4. Name the likely driver: more runs, longer inputs, a model change, or a new workflow.
5. Mark the driver "Shown in run logs" or "Unconfirmed".
6. Write one ai_spend_alerts row per jump.

Output, for Slack:
- One line per jump: workflow, owner, spend vs normal range, likely driver, driver status
- Teams past [EDIT: 80%] of monthly budget
- Unassigned spend for the day

Rules:
- Every figure carries its source: the billing row or run log, and its date.
- Never state a driver as confirmed unless the run logs show it.
- Leave out any jump you can't tie to data.
- Report only. Never pause a workflow or change a model.
- No personal emails or phone numbers in the output.
```

Instructions, AI Spend Monitor: Weekly Spend Summary:

```markdown
Goal: Give finance and Business Systems one weekly view of AI spend and what changed.

Inputs: last week's usage and cost, budgets, and ai_spend_alerts rows with owner notes.

Steps:
1. Total last week's spend by workflow, team and model, with the change from the week before.
2. Show each team's month-to-date spend against budget.
3. List the week's alerts with driver, driver status and owner note.
4. Show the share of spend tied to a named workflow and owner, and the Unassigned total.

Output: a one-page email: totals, top [EDIT: 5] changes, budget status by team, alerts, unassigned spend.

Rules:
- Every figure carries its source table and date range.
- Mark any driver without an owner note as "Owner has not replied".
- Leave out any figure you can't tie to a source row.
- No personal emails or phone numbers in the output.
```

First test: run AI Spend Monitor: Daily Spend Check by hand over the last three months. Explain each past cost jump before turning on the condition routine. Measure: days between a cost rise starting and its owner being warned; share of AI spend tied to a named workflow and owner.

Gaps: spend ties to a workflow only if run logs carry a workflow tag; the rest shows as Unassigned. Warnings go to one Slack destination, not to each owner directly.

Status: Ready — runs on AI billing, run logs and team budgets modeled in Omni; no connector needed

## Permission Parity Check

One read-only agent compares each person's and AI tool's access with what their role allows. It runs weekly and soon after HR records a leaver or move. Access changes only after a person approves. Library type: Workflow (A41).

| Setting | Value |
| --- | --- |
| Name | Permission Parity Check |
| Description | One review list: leavers with live accounts, access beyond role, AI connections that see more than their users, and roles that differ by tool |
| Tools | Query data ([EDIT: HR directory topic] for joiners, movers and leavers); Query data ([EDIT: access topic] with user, role and permission exports) or Custom connector to [EDIT: each core tool's admin console] (list users, roles, permissions); Custom connector to [EDIT: the AI tool] (connection settings and scopes); Create / Write to CSV table (access_flags); Add input column (Admin decision), (Removed on) |
| LLM settings | Thinking: high; max steps 40; max duration 20 min |
| Run it | "Run the Permission Parity Check" or "Run the Permission Parity Check for [EDIT: one tool]" |
| Routine | Schedule, Mondays [EDIT: 6:00 AM], email to [EDIT: IT and tool admins group]. Second routine: Condition mode, hourly, runs when the HR directory topic shows a leaver or role change since the last check; email to [EDIT: IT lead]. |
| First test | A read-only table for five core tools checked against the HR leaver list, plus one AI tool's connections; each tool's admin reviews every flag |
| Measure | Leavers with active access found and removed; days from a role change to matching access in every tool |

Table access_flags: checked_on, subject, subject_type (Person / AI connection), tool, hr_role, hr_status, access_in_tool, expected_access, issue (Leaver with live account / Access beyond role / AI connection sees more than its users / Same role, different access), evidence, unclear, proposed_action, Admin decision (input column: Removal approved / Keep / Ask manager), Removed on (input column).

Instructions:

```markdown
Goal: Find every place where access doesn't match role, for people and for AI tools, in one review list.

Inputs: HR directory with role, status and leave date; users, roles and permissions from each tool; the AI tool's connection settings.
[EDIT: The five core tools to check first.]
[EDIT: Role-to-access table: for each role, the access each tool should grant.]
[EDIT: The AI tool and the people who use it.]

Steps:
1. Pull active accounts, roles and permissions from each tool.
2. Match each account to an HR record by work email or employee ID. List accounts with no match as "Unmatched".
3. Flag every leaver with an active account in any tool.
4. Compare each person's access with the role-to-access table. Flag access beyond role.
5. Flag roles that have different access in different tools.
6. For the AI tool, compare what each connection can read with what its users can open. Flag data they couldn't open.
7. For each flag, propose one action, such as removing an account or narrowing a connection.
8. Write the flags to access_flags. Keep decisions already entered.

Output: an email grouped by tool:
- Leavers with live access first, with leave date
- AI connections that see more than their users
- Access beyond role
- Roles with different access across tools
- Unmatched accounts and anything unclear

Rules:
- Every flag carries its evidence: the tool's user or permission record, the HR record, and the date read.
- Mark anything you can't match or read as "Unclear"; don't guess.
- Read only. Never remove, disable or change access. Admins act after approval.
- Name people by work name and HR ID only. No personal emails or phone numbers in the output.
```

Gaps: no catalog connector reads admin consoles, so each tool needs a custom connector or a modeled access export. HR changes are caught within an hour at best, since event triggers are not available yet.

Status: Needs connector — custom connector to the AI tool, plus admin-console connectors unless access exports are modeled

## AI Tool Intake Review

Two narrow agents share one intake table. One pre-fills the security review for each AI tool request. A monthly check finds AI tools that skipped intake. Library type: Workflow (A42).

| Setting | AI Tool Intake Review: Intake Pre-fill | AI Tool Intake Review: Unapproved AI Check |
| --- | --- | --- |
| Job | Pre-fill the security questions from past reviews and the vendor's public pages, and list the systems and data the tool would touch | Find AI tools in expense and sign-in records that never went through intake |
| Tools | Web search; Notion connector (search, get page) or Query data ([EDIT: past reviews topic]); Query data (ai_tool_intake); Create / Write to CSV table (ai_tool_intake); Add input column (Security decision), (Allowed data types) | Query data ([EDIT: expense topic], [EDIT: sign-in topic], ai_tool_intake); Web search (check unfamiliar vendors); Create / Write to CSV table (unapproved_ai) |
| LLM settings | Thinking: high; max steps 30; max duration 15 min | Thinking: medium; max steps 25; max duration 15 min |
| Routine | None. Run per request: "Run AI Tool Intake Review: Intake Pre-fill for [tool] requested by [team]". | Schedule, monthly on the [EDIT: 1st, 9:00 AM], email to [EDIT: security lead] |

Table ai_tool_intake: requested_on, tool, vendor, requesting_team, question, prefilled_answer, source, source_date, answer_status (Sourced / Gap), systems_touched, data_types, Security decision (input column: Approve / Approve for limited data / Reject), Allowed data types (input column). The agent also writes one Summary row per tool (question = Summary). Security fills Security decision and Allowed data types on that row only, and the approved-tools list reads Summary rows.

Instructions, AI Tool Intake Review: Intake Pre-fill:

```markdown
Goal: Pre-fill a requested AI tool's security review, with a source per answer, so reviewers check only what is new or missing.

Inputs: tool name, vendor website, requesting team, and the systems and data types the tool would connect to.
[EDIT: Your standard security questions, one per line.]
[EDIT: Where past reviews live: @Notion connector or @Query data ([EDIT: past reviews topic]).]

Steps:
1. Find past reviews of this vendor, or of tools with the same function. Reuse matching answers with the review ID and date.
2. Search the web for the vendor's security, privacy and subprocessor pages.
3. Answer each remaining question from those pages, with link and date.
4. Mark every question with no source as "Gap", and say who should fill it: requesting team or security.
5. List the systems and data types the tool would touch.
6. Check ai_tool_intake for approved tools already allowed for the same data types.
7. Write one row per question plus one Summary row to ai_tool_intake.

Output: a one-page intake:
- Summary: tool, team, systems, data types
- Pre-filled answers with sources
- Gaps for the requesting team; gaps for security
- Approved tools that already cover the same data types

Rules:
- Every answer carries a link or past review ID, and its date.
- Label vendor claims as "Vendor states".
- Leave a question as Gap rather than infer an answer.
- Never mark a tool approved. Security decides.
- Don't contact the vendor. No personal emails or phone numbers in the output.
```

Instructions, AI Tool Intake Review: Unapproved AI Check:

```markdown
Goal: Find AI tools in use that skipped intake, and suggest an approved option for security to share.

Inputs: last month's expense lines and sign-in apps; ai_tool_intake decisions.
[EDIT: Expense categories and merchant names to scan.]

Steps:
1. List expense lines and sign-in apps from last month that look like AI tools.
2. For any unfamiliar vendor, search the web to check what it does.
3. Match each against ai_tool_intake. Keep only tools with no approved row.
4. For each, suggest an approved tool allowed for the same kind of data, if one exists.
5. Write the results to unapproved_ai.

Output: an email listing each unapproved AI tool, the team, the evidence, and the suggested approved option.

Rules:
- Every finding carries its expense line ID or sign-in app ID, and its date.
- Leave out tools you can't tie to a record.
- Name teams, not individuals. No personal emails or phone numbers in the output.
- Report only. Never block a tool or contact users.
```

First test: run the next three AI tool requests through intake. Back-test on one past review and compare the pre-filled answers with the reviewer's own. Measure: days from request to decision; share of pre-filled answers reviewers accept unchanged.

Gaps: a submitted request can't start the agent yet; someone runs it, or an hourly condition routine watches a modeled request table. Spotting AI tools in expense lines depends on merchant names, so some will be missed.

Status: Ready — web search and the Notion connector, with expense and sign-in data modeled for the monthly check

## Model Portability Kit

Omni already keeps an agent's instructions apart from its LLM setting. This kit adds saved test cases, a test copy of the workflow per model, and a comparison agent; nothing switches automatically. Library type: Workflow + dataset (A43).

| Setting | Model Portability Kit: Test Run Current and Model Portability Kit: Test Run Candidate (one copy per model) | Model Portability Kit: Compare |
| --- | --- | --- |
| Job | Run the workflow's instructions on each saved case and record the output | Compare current and candidate outputs with approved answers, and flag steps that changed |
| Tools | The workflow's own tools; Query data (portability_cases); Create / Write to CSV table (portability_runs) | Query data (portability_cases, portability_runs); Python (match scoring); Create / Write to CSV table (portability_report); Add input column (Owner decision) |
| LLM settings | Same Thinking as the workflow; max steps 40; max duration 20 min; LLM set to [EDIT: current model] in one copy and [EDIT: candidate model] in the other | Thinking: high; max steps 20; max duration 15 min |
| Routine | None. Run each copy by hand: "Run Model Portability Kit: Test Run Current", then "Run Model Portability Kit: Test Run Candidate" | None. Run after both copies finish: "Run Model Portability Kit: Compare for [workflow]" |

Tables: portability_cases: workflow, case_id, input, approved_answer, approved_by, approved_on, source_record. portability_runs: run_on, workflow, model, case_id, output. portability_report: workflow, case_id, current_matches, candidate_matches, format_ok, changed_step, note, Owner decision (input column: Switch / Fix and rerun / Stay).

Instructions, Model Portability Kit: Test Run Current and Model Portability Kit: Test Run Candidate (append to a copy of the workflow's instructions):

```markdown
Test mode. Don't do the normal job. Instead:

Goal: Run the instructions above on each saved case and record the output, so the two models can be compared.

Inputs: portability_cases rows where workflow = [EDIT: workflow name].
[EDIT: Model label for this copy, e.g. current or candidate.]
[EDIT: Cases per run, e.g. 10. Run again until every case has a row.]

Steps:
1. For each case, follow the instructions above using only the case input.
2. Write one portability_runs row: run date, workflow, model label, case ID, output.
3. Don't send, post or change anything outside portability_runs.

Output: one portability_runs row per case, and a count of cases run and failed.

Rules:
- Never read the approved answer before writing the output.
- If a case can't be completed, write "Failed" and the reason.
- No personal emails or phone numbers in portability_runs.
```

Instructions, Model Portability Kit: Compare:

```markdown
Goal: Show which steps break on the candidate model, so the owner fixes only those and keeps the rest.

Inputs: portability_cases and portability_runs for [EDIT: workflow name], with model labels [EDIT: current] and [EDIT: candidate].
[EDIT: What counts as a match: same facts, same format, or exact text.]

Steps:
1. For each case, score the current and candidate outputs against the approved answer: match or no match.
2. Check the candidate output's format against the approved answer's format.
3. Where the candidate fails and the current model passes, name the instruction step most likely at fault.
4. Compare output length between the two models.
5. Write one portability_report row per case.

Output: a report with
- Match rate for each model, on all cases
- Cases the candidate got wrong, grouped by the step at fault
- Format problems
- Output length, side by side
- Steps the owner should edit, in order

Rules:
- Every score cites its case ID and the two run rows.
- Call output length a rough proxy for cost unless billing data is modeled.
- Suggest only. The owner approves any switch, one workflow at a time.
- No personal emails or phone numbers in the output.
```

First test: move one workflow's instructions and 30 real past cases into the kit. Run them on the current model and one alternative, and compare side by side before any switch. Measure: hours to move a workflow to a new model; share of test cases that still match approved answers after the move.

See also: Agent Evaluation & Pilot Scorecard (A45), which uses the same saved-case method to test version changes; load the same cases into portability_cases and eval_cases rather than collecting them twice.

Gaps: candidates are limited to the LLMs Omni offers in agent settings. Real cost per run shows only if usage billing is modeled; otherwise output length stands in, and the owner reads run time from each agent's run history.

Status: Ready — uploaded tables only; the candidate must be an LLM Omni offers

## AI Change Ledger & Safety Controls

Two narrow agents and a paste-in block. Every agent that proposes a change logs it first, checks a pause switch, and never writes to the target system. Library type: Workflow + dataset (A44).

| Setting | AI Change Ledger & Safety Controls: Ledger Guard | AI Change Ledger & Safety Controls: Weekly Ledger Summary |
| --- | --- | --- |
| Job | Flag incomplete or duplicate entries, and auto-pause any agent whose rejections pass the limit | Report volume, approvals, rejections, reversals and pauses |
| Tools | Query data (change_ledger, agent_controls); Create / Write to CSV table (agent_controls); Add input column (Paused) | Query data (change_ledger, agent_controls) |
| LLM settings | Thinking: medium; max steps 15; max duration 5 min | Thinking: medium; max steps 10; max duration 5 min |
| Routine | Condition mode, hourly. It runs when an agent not yet auto-paused has more than [EDIT: 5] rejections or [EDIT: 200] proposed changes in 24 hours. It also runs when ledger rows logged since the last check lack reasoning or sources. Deliver to Slack [EDIT: #ai-changes channel]. | Schedule, Fridays [EDIT: 9:00 AM], email to [EDIT: GTM Engineering, RevOps and security group] |

Table change_ledger: action_id, logged_at, agent, system, record_id, field, before_value, after_value, reasoning, sources, impact (High / Low), Decision (input column: Approve / Reject), Status (input column: Applied / Reverted). Table agent_controls: agent, owner, backup, Paused (input column: Yes / No), auto_paused (Yes / No), auto_pause_reason, updated_at.

Ledger block, paste into the Rules of every agent that proposes changes. Give that agent Query data (agent_controls, change_ledger), Create / Write to CSV table (change_ledger) and Add input column (Decision), (Status):

```markdown
Before proposing any change:
1. Query agent_controls. If Paused or auto_paused is Yes for this agent, stop and report "Paused".
2. Build the action ID: agent, record ID, field, and run date. Query change_ledger for it.
3. If the ID exists, finish that row. Never add a second row for it.
4. Otherwise write one change_ledger row: action ID, agent, system, record ID, field, before value, proposed value, one-sentence reasoning, sources with dates.
5. Set impact to High if [EDIT: it changes owner, stage, amount, or deletes anything]; else Low.
6. Never write to the target system. A person applies approved changes and marks Applied or Reverted.
```

Instructions, AI Change Ledger & Safety Controls: Ledger Guard:

```markdown
Goal: Keep the ledger complete and stop an agent quickly when its changes start going wrong.

Inputs: change_ledger and agent_controls.
[EDIT: Rejection limit: more than 5 in 24 hours.]
[EDIT: Volume limit: more than 200 proposed changes per agent in 24 hours.]

Steps:
1. Find ledger rows from the last 24 hours that lack reasoning, sources, or before and after values.
2. Find any action ID that appears more than once.
3. Count rejections and proposed changes per agent in the last 24 hours.
4. For any agent past either limit, set auto_paused to Yes in agent_controls with the reason.
5. Add an agent_controls row for any agent in the ledger that has none.

Output, for Slack:
- Agents auto-paused, with the reason and counts
- Incomplete rows by agent, with action IDs
- Duplicate action IDs

Rules:
- Every flag cites its action IDs and times.
- Only set auto_paused. Never clear it, and never change the Paused input column; the owner does that.
- Never touch change_ledger decisions or the target systems.
- No personal emails or phone numbers in the output.
```

Instructions, AI Change Ledger & Safety Controls: Weekly Ledger Summary:

```markdown
Goal: Give owners, RevOps and security one weekly view of every AI change.

Inputs: change_ledger and agent_controls for the last 7 days.

Steps:
1. Count proposed changes per agent, split by impact.
2. Count approvals, rejections, applied changes and reversals per agent.
3. List agents paused or auto-paused now, with reason and updated_at.
4. Show the share of rows with complete reasoning and sources.
5. List High impact changes still waiting for a decision, oldest first.

Output: a one-page email with those five sections.

Rules:
- Every count cites the table and date range.
- No personal emails or phone numbers in the output.
```

First test: one suggestions-only agent with the ledger, review queue, retry check and pause switch. Add a timed stop drill and a replay of past retries. Nothing writes back until the ledger has been checked. Measure: share of AI changes logged with complete reasoning and sources; time to stop, trace and undo a bad change.

Gaps: the pause switch works only because each agent checks it; to stop an agent outright, turn off its routine. Applied and reversed changes are known only when people mark them.

Status: Ready — uploaded tables only; no connector needed

## Agent Evaluation & Pilot Scorecard

Two narrow agents. A scorer checks an agent's outputs on saved real cases after every change. A weekly scorecard compares accuracy and review time with doing the task by hand. Library type: Workflow + dataset (A45).

| Setting | Agent Evaluation & Pilot Scorecard: Eval Scorer | Agent Evaluation & Pilot Scorecard: Pilot Scorecard |
| --- | --- | --- |
| Job | Score an agent version's outputs on all saved cases and flag only what failed or changed | Compare accuracy and review minutes with the agreed baseline each week |
| Tools | Query data (eval_cases, eval_runs, eval_results); Python (scoring); Create / Write to CSV table (eval_results); Add input column (Reviewer check) | Query data (eval_results, eval_cases, [EDIT: the agent's live output table]) |
| LLM settings | Thinking: high; max steps 25; max duration 15 min | Thinking: medium; max steps 15; max duration 10 min |
| Routine | None. Run after each change: "Run Agent Evaluation & Pilot Scorecard: Eval Scorer for [agent] version [label]" | Schedule, Fridays [EDIT: 9:00 AM], email to [EDIT: pilot sponsor] |

Tables: eval_cases: agent, case_id, input, accepted_answer, is_exception, added_on, source_record. eval_runs: written by a test copy of the agent under test, set up as in Model Portability Kit (A43): run_on, agent, version, case_id, output. eval_results: scored_on, agent, version, case_id, result (Pass / Fail), changed_from_last (Better / Worse / Same), note, Reviewer check (input column: Agree / Disagree). The agent's live output table gets two input columns: Review mark (Used as is / Edited / Redone) and Review minutes.

Instructions, Agent Evaluation & Pilot Scorecard: Eval Scorer:

```markdown
Goal: After every change to an agent, show what got better or worse on real past cases, so people review only those.

Inputs: eval_cases and eval_runs for [EDIT: agent name], version [EDIT: version label]; the last scored version in eval_results.
[EDIT: What counts as a pass: same facts, same decision, or same format.]

Steps:
1. Score each run against its accepted answer: Pass or Fail, with a one-line note.
2. Compare each result with the last scored version: Better, Worse or Same.
3. Write one eval_results row per case.
4. Pull out cases that failed or changed for reviewers.

Output:
- Pass rate on all cases and on exceptions, this version and last
- Cases that got worse, then cases that got better, each with case ID
- A short list for reviewers: only failed or changed cases

Rules:
- Every score cites its case ID and run date.
- Never edit an accepted answer. A disputed answer goes to the reviewer list.
- No personal emails or phone numbers in the output.
```

Instructions, Agent Evaluation & Pilot Scorecard: Pilot Scorecard:

```markdown
Goal: Show each week whether the agent is accurate and whether checking it takes less time than doing the task by hand.

Inputs: eval_results; the live output table with Review mark and Review minutes.
[EDIT: Baseline minutes to do one task by hand.]
[EDIT: The two or three success measures the team agreed.]
[EDIT: Decision date and sponsor.]

Steps:
1. Report the latest pass rate on all saved cases and on exceptions.
2. From live outputs this week, count used as is, edited and redone.
3. Compare median review minutes with the baseline.
4. List outputs, grouped by [EDIT: task type column, if the live table has one], whose review minutes exceed the baseline.
5. List live outputs marked Redone whose input is not yet in eval_cases, as candidate new cases.

Output: a one-page scorecard with
- Each agreed measure against baseline
- The counts above
- Tasks to fix or return to people
- New cases to add
- Days until the decision date

Rules:
- Every number cites its table and date range.
- Report outputs with no review mark as "Not reviewed"; don't count them as used.
- The sponsor decides whether to expand, fix or stop; the scorecard only reports.
- No personal emails or phone numbers in the output.
```

First test: one agent and 50 real past cases, messy ones included. Score the current version, agree the scorecard, then run two weeks with every output reviewed and marked used as is, edited or redone. Measure: review and correction minutes per output against doing the task by hand; share of real cases, exceptions included, the agent gets right.

See also: Model Portability Kit (A43) for switching models; you can reuse eval_cases as portability_cases instead of building a second case set.

Gaps: these agents don't run the agent under test, so each eval needs a test copy that writes eval_runs. Review time is known only if reviewers fill the input columns.

Status: Ready — uploaded tables plus a test copy of the agent under test; no connector needed

## Show-Your-Work Answers

Not an agent: an Omni skill any template can follow, so each answer shows its steps, its sources and what is still unknown. Library type: Agent standard (A46).

| Setting | Value |
| --- | --- |
| Skill identifier | /show-your-work |
| Description | Each answer lists its steps, links every fact to its source, and marks what is inferred or unknown |
| Owner | [EDIT: GTM Engineering or Business Systems] sets the skill and checks new agents against it |
| Used by | Copiers may add the line "Follow /show-your-work." to any template's Rules once the skill exists and they confirm an agent can reference a skill. Routines can also reference it by its identifier. |
| First test | Apply it to one agent already in use; two users check 20 answers each: can they follow the steps, and does every fact have a source that supports it? |
| Measure | Share of sampled answers where every fact has a source that supports it; minutes to trace an answer back to its records |

Skill text:

```markdown
Goal: Make every answer checkable. A reader can see what you did, where each fact came from, and what is still unknown.

While you work:
1. Keep a step log in plain English, with times: each search, each record or page read, each table written, each change proposed.

In the answer:
2. Tag each fact with its source: a link for a web page, or the system and record ID for internal data. Add the date read.
3. For internal records, keep the field names and values you used, so the answer can be traced after the record changes.
4. Label anything you worked out yourself as "Inferred", with a one-line reason.
5. End with "Unknown": what you looked for and couldn't find.

Before you finish:
6. Reread each fact. Flag any fact with no source, or whose source doesn't support it. Fix it or move it to Unknown.
7. Add "Steps taken" after the answer: the step log, in short form.
8. If you can write to a table, save the answer, step log and sources together in [EDIT: answer_log], with the run date.

Rules:
- Never present a guess as a fact.
- Never cite a source you didn't open in this run.
- Cite record IDs, not personal emails or phone numbers.
```

Gaps: Confirm an automation agent's instructions can reference a skill; if not, paste this text into each agent's Rules. The checking pass is the agent reviewing itself, so the 20-answer human check stays the real test.

Status: Ready — a skill needs no data or connector

## Shared Team Agents

One agent turns a personal AI prompt that works into a draft shared team agent, with an owner, documented inputs and plain-English settings. Library type: Workflow (A47).

| Setting | Value |
| --- | --- |
| Name | Shared Team Agents |
| Description | Rebuilds a personal AI prompt as a shared Omni agent spec with an owner, inputs, editable settings and saved test examples |
| Tools | Query data ([EDIT: topics the original tool reads], to check fields exist); Create / Write to CSV table (team_agents); Add input column (Owner approval), (Change request), (Requested on), (Live on), (Engineer needed) |
| LLM settings | Thinking: medium; max steps 20; max duration 10 min |
| Run it | "Run Shared Team Agents" and paste the personal prompt, its steps, [EDIT: 3 to 5] sample outputs, and the proposed owner |
| Routine | Optional: Schedule, first Monday of each month [EDIT: 9:00 AM], email to [EDIT: GTM Engineering lead] with open change requests |
| First test | One personal tool colleagues already ask for, rebuilt as a shared agent for one team, with no automatic actions; log each change request, how long it took and whether an engineer was needed |
| Measure | Weekly users of the shared agent beyond its builder; days from a small change request to the change going live |

Table team_agents: drafted_on, agent_name, team, owner, backup, built_from, inputs, data_access, connections_needed, needs_engineer (Yes when a new connection or permission is needed), test_examples, Owner approval, Change request, Requested on, Live on, Engineer needed (input columns).

Instructions:

```markdown
Goal: Rebuild a useful personal AI prompt as a team agent that teammates can run and its owner can change without an engineer.

Inputs: the pasted prompt, its steps, [EDIT: 3 to 5] sample outputs, the nominating teammate and the proposed owner.
[EDIT: The team that will use it and where its data lives.]

Steps:
1. If no prompt was pasted (routine run), skip to step 8.
2. Read the prompt and samples. Write what the tool does in one sentence.
3. Rewrite it as Goal, Inputs, Steps, Output and Rules, the format of this template library.
4. Move every value a person may want to change into plain-English settings marked as EDIT lines: instructions, templates, lists, thresholds.
5. List the data it needs. Use @Query data to check each field exists in a modeled topic; mark missing ones.
6. Name the tools it needs. Mark any new connection or permission "Needs GTM Engineering".
7. Turn the samples into saved test examples, each an input and an accepted answer. Write a team_agents row.
8. On a routine run, list open change requests from team_agents, with days waiting and whether an engineer is needed.
9. For each open change request, draft the changed EDIT line. List the saved test examples the owner should rerun before approving. The owner fills Owner approval and Live on.

Output: a paste-ready agent spec (settings table, instructions block, test examples) and open questions for the owner. On a routine run, the change request list, each with its drafted EDIT line and the test examples to rerun.

Rules:
- Keep the original's behavior. Note any change you made and why.
- No automatic actions: the draft proposes; people send messages and change records.
- Never give the agent wider data access than its users already have. Flag it if the original needed more.
- Don't copy personal emails, phone numbers, passwords or keys from the original prompt.
```

Gaps: check that a shared Omni agent runs with each teammate's own data permissions before sharing it. Weekly users beyond the builder need agent run history, which this template can't read.

Status: Ready — modeled data only; new connections go to GTM Engineering
