# Sales and marketing templates

17 templates. Lines marked [EDIT: …] are the ones to change when you copy a template.

## Contact Data Freshness

One agent checks contacts before outreach and proposes field-by-field corrections with a source for each. An ops owner approves every change. Library type: Agent (A01).

| Setting | Value |
| --- | --- |
| Name | Contact Data Freshness |
| Description | Checks title, employer, email and phone fields before outreach and marks each confirmed, changed or unknown, with source and date |
| Tools | Web search; Query data ([EDIT: CRM contacts topic], [EDIT: email bounces topic]) or Salesforce connector (get contact, get account); Create / Write to CSV table (contact_checks); Add input column (Decision); Custom connector to [EDIT: email checker or data vendor] (optional, mail domain and phone checks) |
| LLM settings | Thinking: medium; max steps 40; max duration 20 min |
| Run it | "Run Contact Data Freshness on my next 50 prospects", or upload a prospect list as a table first |
| Routine | Schedule, Mondays [EDIT: 6:00 AM], Run as Contact Data Freshness, on [EDIT: contacts in active sequences]. Deliver by email to [EDIT: RevOps owner]. |
| First test | One rep's next 200 prospects plus last month's bounced emails, run in batches. Compare the marks with what the rep finds by hand. |
| Measure | Bounce rate on checked lists against unchecked ones; share of proposed corrections the ops owner approves unchanged |

Table contact_checks: checked_on, contact_id, owner, field (Title / Employer / Email / Phone), status (Confirmed / Changed / Unknown), proposed_value (title and employer only), source_link, source_date, note, Decision (input column: Approve / Reject / Fixed).

Instructions:

```markdown
Goal: Check each contact's title, employer, email and phone before outreach. Propose corrections with a source, for an ops owner to approve.

Inputs: up to [EDIT: 50] contacts from an uploaded list, or [EDIT: the saved view of CRM contacts due for outreach this week].
[EDIT: The roles we target, e.g. "Head of RevOps, VP Sales".]
[EDIT: Days since last check before a contact is due again: 90.]

Steps:
1. Pull each contact's title, employer, email domain, phone fields and last update date from @Query data or @Salesforce connector.
2. Pull past bounces for each contact from @Query data [EDIT: bounces topic].
3. Search the web for the person's current public profile, company team page, or a hiring or departure announcement.
4. Compare title and employer with what you found. Mark each field Confirmed, Changed or Unknown.
5. Check that the email domain matches the current employer. Check it receives mail with [EDIT: @email checker connector]. With no checker, mark delivery Unknown.
6. Mark each phone field Confirmed only when [EDIT: @data vendor connector] returns the same number with a date. Otherwise mark it Unknown.
7. Flag anyone whose current title no longer matches a target role.
8. Flag anyone now at a new employer, and name the old and new account owners.
9. Write one row per field to @contact_checks.

Output:
- The contact_checks table, one row per field checked.
- An email summary: counts of Confirmed, Changed and Unknown; job changers with both account owners; contacts who no longer fit a target role; contacts with past bounces.

Rules:
- Every Confirmed or Changed mark carries a source link and its date. With no source, mark Unknown.
- Leave out anything you can't source. Don't guess a new title or employer.
- Never write to the CRM and never contact anyone. The ops owner decides each row in the Decision column.
- Don't print email addresses or phone numbers. Name the field and its status.
- Treat a profile not updated in [EDIT: 12 months] as weak evidence, and say so.
```

See also: CRM Data Quality Queue (A33) for duplicate and incomplete records inside the CRM, as opposed to fields that have gone out of date. Champion & Leadership Change Response (A25) for key contacts at existing clients, where a job change calls for backup contacts and a plan review rather than a field correction.

Gaps: web search allows 5 searches per turn, so large lists run in batches. Mail delivery checks need an email checker connector; without one, delivery stays Unknown.

Status: Ready — works with modeled CRM data or Salesforce plus web search; the email checker connector is optional.

## Account Research Brief

One agent, run on demand, that writes a sourced one-page brief on any account; an optional routine refreshes it before meetings. Library type: Agent (A02).

| Setting | Value |
| --- | --- |
| Name | Account Research Brief |
| Description | A sourced one-page brief on any account before a rep touches it |
| Tools | Web search; Salesforce connector (get account, list activities, list opportunities) or Query data ([EDIT: CRM accounts and activity topic]); Query data ([EDIT: meetings topic], research_briefs); Create / Write to CSV table (research_briefs, optional, keeps past briefs for refreshes) |
| LLM settings | Thinking: medium; max steps 15; max duration 5 min |
| Run it | "Run Account Research Brief for acme.com" in the Omni Agent, or the Run button |
| Routine (optional) | Condition mode, checked weekdays [EDIT: 7:00 AM], Run as Account Research Brief. Condition: "an account owned by [EDIT: team] has a meeting in the next [EDIT: 2] days". Needs meetings modeled in Omni. Deliver by Slack to [EDIT: the account team, one user or up to 8 users]. |
| First test | Briefs for 25 accounts from one rep's list, side by side with that rep's own research. Refreshed briefs for five upcoming client meetings, checked by whoever runs each meeting. |
| Measure | Research minutes per account, before and after; share of briefs reps rate "usable as is"; client meetings where the brief missed a change the client raised |

Instructions:

```markdown
Goal: Write a one-page brief on the account named in the request, so a rep can start outreach without opening other tabs.

Inputs: an account name or domain. When the routine runs it, each account owned by [EDIT: team] with a meeting in the next [EDIT: 2] days, from @Query data [EDIT: meetings topic].
[EDIT: Our ICP is <industries>, <employee range>, <regions>, using <tools or stack signals>.]

Steps:
1. Find the account in @Salesforce: owner, open opportunities, and the last [EDIT: 90] days of activity. If it isn't there, say so and continue.
2. Search the web for the company's own site, news from the last [EDIT: 90] days, open job posts and leadership pages. Prefer the company's site and named publications.
3. If @research_briefs holds an earlier brief for this account, lead with what changed since that brief, each point dated.
4. Write the brief. If the research_briefs table is in use, save the brief there with today's date.

Output, in this order:
- Snapshot: what they do, size, HQ (2 lines)
- ICP fit: Fit, Partial or No fit, with the reason against our ICP
- What changed recently: up to [EDIT: 5] items, each dated
- Likely buying roles: titles; names only if a source names them
- Suggested angle: 2 sentences tied to one dated item
- Sources: one link per fact

Rules:
- Every fact carries a source link and a date. If you can't source it, leave it out.
- Mark inferences with "likely".
- Read only. Don't change CRM records or contact anyone.
- No personal emails or phone numbers.
- Under [EDIT: 350] words.
```

See also: Account History Brief (A19), which briefs existing clients from our own CRM, call, ticket and chat records. This template's table is research_briefs so the two never share a table.

Gaps: no calendar trigger yet, so the meeting refresh needs meetings in a modeled table; 5 web searches per turn caps the research depth.

Status: Ready — works with web search and Salesforce or modeled CRM data; the meeting refresh needs meetings modeled.

## ICP Fit & Shared Target List

Two agents share the criteria: one drafts fit criteria from past wins and losses, the other builds one scored target list. Both teams review before anything reaches the CRM. Library type: Agent (A03).

| Setting | ICP Fit & Shared Target List: ICP Criteria Drafter | ICP Fit & Shared Target List: Target List Builder |
| --- | --- | --- |
| Job | Draft written fit criteria from won and lost deals for sales and marketing to agree | Find matching companies, fill in missing facts, score each account, propose a tier and owner |
| Tools | Query data ([EDIT: opportunities topic], [EDIT: accounts topic]); Create / Write to CSV table (icp_criteria); Add input column (Leads decision) | Query data (icp_criteria, target_list, [EDIT: accounts topic]); Web search; Create / Write to CSV table (target_list); Add input column (Sales decision); Add input column (Marketing decision) |
| LLM settings | Thinking: high; max steps 15; max duration 10 min | Thinking: medium; max steps 40; max duration 20 min |
| Routine | None; run on demand, then again each [EDIT: quarter] | Schedule, Mondays [EDIT: 5:00 AM], email to [EDIT: group with the RevOps owner, a sales lead and a marketing lead] |

Table icp_criteria: criterion, type (Must have / Nice to have / Exclude), how_to_check, won_count, lost_count, date_range, status (Draft), Leads decision (input column: Agreed / Change / Drop).

Table target_list: added_on, account_name, domain, in_crm (Yes / No), size, industry, location, field_sources, criteria_met, criteria_missed, criteria_unchecked, score, proposed_tier, proposed_owner, reason, Sales decision (input column: Accept / Reject / Change tier), Marketing decision (input column: Accept / Reject / Change tier).

Instructions, ICP Fit & Shared Target List: ICP Criteria Drafter:

```markdown
Goal: Draft fit criteria from what our won and lost deals have in common, for sales and marketing to agree.

Inputs: [EDIT: deals closed in the last 24 months] from @Query data.
[EDIT: Fields to compare, e.g. industry, employee count, region, tools used, deal size, sales cycle.]

Steps:
1. Pull won and lost deals with their account fields.
2. For each field, compare how often a value appears in won deals against lost deals.
3. Keep patterns that appear in at least [EDIT: 5] won deals.
4. Write each as a criterion: Must have, Nice to have or Exclude. Say how to check it from public sources.
5. Write the draft to @icp_criteria with status Draft.

Output: the icp_criteria table and a one-page summary: each criterion, the won and lost counts behind it, and fields too sparse to use.

Rules:
- Every criterion names its deal counts and the date range they came from.
- Leave out patterns with too few deals to count. Say which fields were mostly blank.
- Don't fill the Leads decision column. Sales and marketing leads mark each criterion Agreed there.
- Don't name individual buyers. No personal emails or phone numbers.
```

Instructions, ICP Fit & Shared Target List: Target List Builder:

```markdown
Goal: Build one ranked target list that sales and marketing both work from, with the reason behind every score.

Inputs: rows in @icp_criteria where Leads decision is Agreed.
[EDIT: CRM accounts with blank size, industry or location, from the accounts topic.]
[EDIT: New accounts to find per run: 50.]
[EDIT: Tier rules, e.g. Tier 1 meets every must-have and two nice-to-haves.]
[EDIT: Owner rule, e.g. by region or named account list.]

Steps:
1. Read the agreed criteria. If none are Agreed, stop and say so.
2. Pull CRM accounts with blank size, industry or location. Fill each from the company site, job posts, news or business registries.
3. Search the web for new companies that meet the must-have criteria. Skip any already in the CRM or in @target_list.
4. Score each account. List the criteria met, missed and not checkable.
5. Propose a tier and owner with the rules above.
6. Write each account to @target_list.

Output: the target_list table ranked by score, and an email listing new top-tier accounts and fields filled since the last run.

Rules:
- Every filled fact carries its source link and date. Leave a field blank when no source confirms it.
- A criterion you can't check counts as unchecked, not met.
- Never write to the CRM. Approved fields go back only after both decision columns say Accept.
- No personal emails or phone numbers.
```

First test: a read-only list of 200 accounts, half CRM accounts with blank fields and half newly found. A sales lead and a marketing lead review it in one session. Measure: hours spent building lists before and after; share of listed accounts both teams accept; meeting rate on top-tier accounts against the rest.

See also: Explainable Lead Score (A08), which can score company fit from the agreed rows in icp_criteria instead of keeping its own list.

Gaps: finding new companies uses many searches at 5 per turn, so size each run to the step limit. Writing approved fields back to the CRM is a manual step in version one.

Status: Ready — runs on modeled won and lost deals and CRM accounts, plus web search.

## Buying Group Mapper

One agent maps likely users, evaluators and approvers at an account or open deal. Each person is marked confirmed, inferred or unknown, with evidence. Library type: Agent (A04).

| Setting | Value |
| --- | --- |
| Name | Buying Group Mapper |
| Description | A buying group map for one account or deal: owning department, users, evaluators and likely approver, with evidence and confidence |
| Tools | Web search; Salesforce connector (get account, list contacts, get opportunity, list opportunities, list contact roles) or Query data ([EDIT: CRM contacts and opportunities topics]); Custom connector to [EDIT: call recorder] (optional, call notes); Create / Write to CSV table (buying_maps, optional) |
| LLM settings | Thinking: high; max steps 30; max duration 15 min |
| Run it | "Run Buying Group Mapper for [account]" or "for opportunity [name]", plus the one contact you know |
| Routine | None for version one; reps run it on demand. Optional: Schedule, Mondays [EDIT: 7:00 AM], Run as Buying Group Mapper, for open deals over [EDIT: $50k] with no approver named. Personalized email to each AE. |
| First test | Maps for 15 open deals checked by each deal owner, plus 10 closed deals to see whether it finds the person who signed |
| Measure | Share of mapped roles reps confirm as correct; deals where the approver was named before the proposal went out |

Table buying_maps (optional): mapped_on, account, opportunity, person, title, role (User / Evaluator / Approver), confidence (Confirmed / Inferred / Unknown), evidence_source, evidence_date.

Instructions:

```markdown
Goal: Map who is likely involved in buying at one account, so the rep knows who to contact next.

Inputs: an account or open opportunity, and any known contact.
[EDIT: The problem we solve, in one sentence, and the department that usually owns it.]
[EDIT: Typical approver by deal size, e.g. over $100k needs a VP or the CFO.]

Steps:
1. Pull the account's contacts, open opportunity, amount and stage from @Salesforce connector.
2. Pull contact roles on our past closed-won deals of similar size, to see who usually signs.
3. Read call notes for this account from [EDIT: @call recorder connector], if connected.
4. Search the web for team pages, public profiles, job posts and leadership announcements in the owning department.
5. Starting from the known contact, find their manager, their peers and the other teams usually involved.
6. Place each person as User, Evaluator or Approver. Mark each Confirmed, Inferred or Unknown.
7. If buying_maps is in use, write one row per person to @buying_maps.

Output:
- Owning department, and why it owns the problem
- A table: name, title, role in the buy, confidence, evidence with source and date
- Likely approver, marked Inferred until confirmed on a call, with the reasoning
- Open roles: roles with no one found, and one question to ask on the next call for each

Rules:
- Every person and title carries a source link and date, or the CRM record it came from.
- Leave out anyone you can't source. Don't guess names.
- Confirmed means a call note or CRM record says so. Public sources alone give Inferred at most.
- Don't add contacts to the CRM or contact anyone. The rep decides who to reach.
- No personal emails or phone numbers.
```

Gaps: who signed past deals is only usable if contact roles are filled in the CRM. Call notes need a call recorder connector or a modeled transcripts table.

Status: Ready — works with web search and Salesforce or modeled CRM data; the call recorder connector is optional.

## Buyer Readiness Signals

Two agents share one signals table. A daily collector writes one dated note per account, and a rep agent gives each rep a short ranked list. Library type: Agent (A05).

| Setting | Buyer Readiness Signals: Signal Notes | Buyer Readiness Signals: Rep Shortlist |
| --- | --- | --- |
| Job | Group intent, website and CRM signals by account, add public news, and write one dated note per account | Give each rep their top accounts with a play: call, send something useful, or wait |
| Tools | Query data ([EDIT: intent topic], [EDIT: website visits topic], [EDIT: CRM activity topic], [EDIT: accounts topic]); Web search; Create / Write to CSV table (account_signals); Add input column (Rep outcome) | Query data (account_signals) |
| LLM settings | Thinking: medium; max steps 40; max duration 20 min | Thinking: medium; max steps 10; max duration 5 min |
| Routine | Schedule, daily [EDIT: 5:00 AM], no delivery | Schedule, weekdays [EDIT: 7:30 AM], personalized email to each rep in [EDIT: SDR and AE group] |

Table account_signals: noted_on, account_id, account_name, owner, fit_score, signals (type, detail, date, source), corroborated (Yes / No), what_it_may_mean, unknowns, suggested_play (Call / Send useful / Wait), priority (Now / Digest), Rep outcome (input column: Conversation / No answer / Not relevant).

Instructions, Buyer Readiness Signals: Signal Notes:

```markdown
Goal: Turn each day's signals into one short, dated note per account that says what triggered it.

Inputs: signals from the last [EDIT: 24 hours] in @Query data.
[EDIT: Pages that suggest buying, e.g. pricing, integrations, case studies.]
[EDIT: Fit score field or fit rules to use.]

Steps:
1. Pull intent alerts, website visits and CRM activity from the period. Group them by account.
2. Drop accounts below [EDIT: the fit threshold].
3. For the top [EDIT: 25] accounts by signal count, search the web for hiring, funding or leadership changes in the last [EDIT: 60] days.
4. Check signals against each other. Mark Corroborated only when fit and two different signal types agree.
5. Flag early signs a search is starting: a new leader in the buying team, related job posts, or a near renewal date (if modeled).
6. Weigh which pages were viewed and how often. A single visit is never a reason to call.
7. Write one row per account to @account_signals. Set priority Now or Digest.

Output: the account_signals table, one row per account per day.

Rules:
- Each signal lists its date and source: the intent vendor, the page viewed, or a news link.
- If the intent vendor gives no topic detail, write "vendor gave no detail".
- An intent score alone is never a reason to call.
- Leave out news you can't source. Don't merge two companies with similar names.
- Don't contact anyone. No personal emails or phone numbers.
```

Instructions, Buyer Readiness Signals: Rep Shortlist:

```markdown
Goal: Give each rep a short ranked list of accounts worth acting on now.

Inputs: today's rows in @account_signals where the owner is the person running this routine.
[EDIT: List length: 5.]
[EDIT: Content to suggest for "send something useful", with links.]

Steps:
1. Pull today's Now rows for this rep. Rank by corroboration, then fit, then recency.
2. Keep the top [EDIT: 5].
3. Set the play: Call only when Corroborated. Otherwise Send useful or Wait.
4. On Fridays, add a section with this week's Digest rows, one line each.

Output, per account:
- What happened and when, with sources
- What it may mean, and what's still unknown
- Suggested play, with one line on why

Rules:
- Repeat sources and dates from the table. Add no new facts.
- Never more than [EDIT: 5] accounts a day.
- Don't send anything to prospects. The rep decides.
- No personal emails or phone numbers.
```

First test: run Buyer Readiness Signals: Signal Notes on last quarter's intent alerts and website visits. Compare its top-ranked accounts with those that actually opened a deal. Measure: share of recommended calls that become real buying conversations; account alerts each rep receives per week, before and after.

See also: Explainable Lead Score (A08), which scores individual leads; use the same list of buying pages in both so a pricing-page visit counts the same way.

Gaps: intent and website visit data must land in the warehouse and be modeled. Learning which signals work depends on reps filling the Rep outcome column.

Status: Ready — works once intent, website visit and CRM activity data are modeled; public signals come from web search.

## Inbound Lead Response

Two agents: an hourly drafter researches each new inbound lead and drafts a reply that fits its source, and a second flags leads still waiting. Library type: Workflow (A06).

| Setting | Inbound Lead Response: Inbound Drafter | Inbound Lead Response: Waiting Lead Flag |
| --- | --- | --- |
| Job | Research each new lead, label its source and request, draft a matching reply | List leads past the agreed reply time with no first reply |
| Tools | Query data ([EDIT: form submissions topic], [EDIT: CRM leads and contacts topic], inbound_drafts); Web search; Create / Write to CSV table (inbound_drafts); Add input column (Rep decision) | Query data (inbound_drafts, [EDIT: email and call activity topic]) |
| LLM settings | Thinking: medium; max steps 25; max duration 10 min | Thinking: low; max steps 10; max duration 5 min |
| Routine | Condition, checked hourly [EDIT: 8 AM to 6 PM weekdays]: "there are form submissions, demo requests or referrals created since the last check". Slack to [EDIT: #inbound channel]. | Schedule, every [EDIT: 2] hours on weekdays, Slack to [EDIT: sales manager] |

Table inbound_drafts: received_at, lead_id, company, owner, source (Demo request / Referral / Ad response / Form fill), request, research_notes (with sources), draft_reply, resource_or_link, drafted_at, Rep decision (input column: Sent as is / Edited and sent / Skip).

Instructions, Inbound Lead Response: Inbound Drafter:

```markdown
Goal: Have research and a reply draft ready for each new inbound lead, so the rep only reviews and sends.

Inputs: new rows in @Query data [EDIT: form submissions topic] since the last run.
[EDIT: How each source shows up, e.g. form name, utm_source, referral field.]
[EDIT: Reply templates: booking link for demo requests, referrer note, resource per ad campaign.]
[EDIT: What we sell, in 2 sentences, and the claims reps may make.]

Steps:
1. Pull new submissions. Skip any already in @inbound_drafts.
2. Match each to CRM records. Note the owner, open deals and recent activity.
3. Search the web for the company: what it does, its size, and one recent dated fact.
4. Label the source and the request.
5. Draft a reply to match. Demo request: the booking link. Referral: name the referrer. Ad response: the resource for that campaign. Other forms: answer the question asked.
6. Write each draft to @inbound_drafts.

Output: rows in inbound_drafts, and a Slack post listing new leads with source, owner and a link to the table.

Rules:
- Research facts carry a source link and date. Leave out anything unsourced.
- Never send a reply. A rep approves, edits and sends each one.
- Don't promise prices, dates or features beyond the approved claims.
- If the lead is a current customer or has an open deal, flag it for the owner at the top instead of drafting.
- No personal emails or phone numbers in the table or the Slack post.
```

Instructions, Inbound Lead Response: Waiting Lead Flag:

```markdown
Goal: Flag inbound leads still waiting for a first reply past the agreed time.

Inputs: @inbound_drafts and @Query data [EDIT: email and call activity topic].
[EDIT: Agreed reply time: 1 business hour.]

Steps:
1. For each lead in inbound_drafts from the last [EDIT: 3] days, find the first outbound email or call to that person.
2. List leads with no first reply past the agreed time.
3. Group by owner. Sort by longest wait.

Output: a Slack message listing owner, company, source and hours waiting. End with today's median time to first reply by source.

Rules:
- Times come from the activity records. Name the field used.
- Leads with no owner go under "Unassigned".
- Don't contact leads. No personal emails or phone numbers.
```

First test: two weeks on demo requests and referrals only, with every draft approved by a rep and time to first reply logged per lead. Measure: time from inbound request to first reply, before and after; meeting rate by lead source.

See also: Same-Day Event Follow-up (A12) for booth scans and event attendees; exclude event-import sources from the form submissions topic so one person doesn't get two drafts. Hot Reply & Intro Router (A15) for replies to outbound sequences and intro offers in the inbox or chat; this template covers new inbound form submissions only.

Gaps: Omni has no form or email trigger yet, so a lead can wait up to an hour for its draft. Form submissions and activity must land in the warehouse and be modeled.

Status: Ready — works once form submissions, CRM records and email and call activity are modeled.

## Campaign Audience Guard

Two agents share one flags table: one checks lists against opt-outs and customers, the other catches clear declines in replies. Nothing is paused automatically. Library type: Workflow (A09).

| Setting | Campaign Audience Guard: List Check | Campaign Audience Guard: Decline Scan |
| --- | --- | --- |
| Job | Match list members and active sequence contacts against opt-outs, do-not-contact lists and current customers | Read recent replies in active sequences and flag clear declines nobody marked |
| Tools | Query data ([EDIT: sequence membership topic], [EDIT: opt-outs topic], [EDIT: CRM customer accounts topic], audience_flags); Create / Write to CSV table (audience_flags); Add input column (Decision) | Custom connector to [EDIT: sequencer or email tool] (list replies) or Query data ([EDIT: reply text topic]); Query data (audience_flags, [EDIT: sequence membership topic]); Create / Write to CSV table (audience_flags) |
| LLM settings | Thinking: low; max steps 20; max duration 10 min | Thinking: medium; max steps 25; max duration 10 min |
| Routine | Schedule, daily [EDIT: 6:00 AM], before the send window; email to [EDIT: RevOps owner]. Also run by hand after each list import. | Schedule, daily [EDIT: 6:30 AM], Slack to [EDIT: #revops channel] |

Table audience_flags: flagged_on, contact_id, list_or_sequence, reason (Opted out / Do not contact / Current customer / Declined in reply), evidence (source tool and date, or reply quote and date), match_strength (Certain / Possible), matched_account, account_owner, Decision (input column: Remove / Keep / Wrong match).

Instructions, Campaign Audience Guard: List Check:

```markdown
Goal: Catch anyone on an outreach list or active sequence who shouldn't be contacted, before the next send.

Inputs: [EDIT: active sequence members and lists imported in the last 7 days] from @Query data.
[EDIT: Every opt-out and do-not-contact source: email tool, sequencer, marketing tool, CRM field.]
[EDIT: How to identify current customers, e.g. account type or active contract field.]
[EDIT: Known client subsidiaries and their domains.]

Steps:
1. Pull everyone on active sequences and recent lists.
2. Match each against every opt-out and do-not-contact source. One opt-out anywhere counts.
3. Match each contact's company domain and name against current customer accounts, including listed subsidiaries.
4. Write a row to @audience_flags for each match, with reason and evidence. Skip people already flagged and decided.

Output: the audience_flags table, and an email with counts by reason, customer matches by account owner, and any list with more than [EDIT: 5%] flagged.

Rules:
- Every flag names the source tool and the date of the opt-out, or the customer record it matched.
- A name match without a domain match is Possible, not Certain.
- Never remove anyone, pause a sequence or contact anyone. The ops owner decides in the Decision column.
- No personal emails or phone numbers in the email.
```

Instructions, Campaign Audience Guard: Decline Scan:

```markdown
Goal: Flag people in active sequences who clearly said no in a reply that nobody marked.

Inputs: replies from the last [EDIT: 3] days in active sequences, from [EDIT: @sequencer connector or reply text topic].

Steps:
1. Pull replies. Skip people already in @audience_flags.
2. Label each reply: Clear decline, Opt-out request, Not now, Auto-reply or Other.
3. For Clear decline and Opt-out request, check whether the sequence still has steps due.
4. Write those people to @audience_flags with reason "Declined in reply" and the exact words.

Output: new rows in audience_flags, and a Slack post with the count of new declines and the sequences they're in.

Rules:
- Quote the words that show the decline, with the reply date.
- When unsure, label Other. Only clear declines like "not interested" or "please stop" get flagged.
- Never reply, unsubscribe or pause anyone. A person reviews each flag.
- No personal emails or phone numbers.
```

First test: a read-only check of all running sequences and the last three list imports. List everyone who declined, opted out or already buys, and hand-check a sample. Measure: people flagged before a message went out; opt-out complaints and already-a-customer replies per month, before and after.

See also: Hot Reply & Intro Router (A15) and Outreach Effectiveness Dataset (A17), which label the same replies for other purposes; align the label lists so a reply isn't marked Interested in one table and a decline in another.

Gaps: Omni can't trigger on a list import or a due send yet, so checks run daily and by hand. Automatic holds need a sequencer connector that can write, and stay off until flags prove accurate.

Status: Ready — works once sequence members, opt-outs and reply text are modeled; otherwise the decline scan needs a sequencer custom connector.

## Personalized Outreach Writer

One agent drafts a short first email per prospect around one sourced reason to talk now, in your team's voice. The rep edits and sends. Library type: Agent (A10).

| Setting | Value |
| --- | --- |
| Name | Personalized Outreach Writer |
| Description | A short first email per prospect built on one dated, sourced trigger, or a plain "no good reason found" |
| Tools | Web search; Query data ([EDIT: best past emails topic], [EDIT: CRM activity topic]) or Salesforce connector (get contact, list activities); Notion connector (get page: voice guide and approved claims) |
| LLM settings | Thinking: medium; max steps 30; max duration 15 min |
| Run it | "Run Personalized Outreach Writer for these 10 prospects" with names and companies, or name a target list view |
| Routine | Optional: Schedule, weekdays [EDIT: 7:00 AM], Run as Personalized Outreach Writer, on [EDIT: prospects added to the target list yesterday]. Personalized email to each rep. |
| First test | Drafts for 30 prospects on one rep's list, mixed with the rep's own emails. The team judges relevance and tries to spot the tool's drafts. |
| Measure | Minutes to a send-ready email; reply rate against the rep's usual emails; share of drafts sent with light edits |

Instructions:

```markdown
Goal: Draft a short first email for each prospect around one specific, sourced reason to talk now.

Inputs: up to [EDIT: 10] prospects (name, company, title), or [EDIT: the target list view].
[EDIT: Link to the voice guide and approved claims page in @Notion connector.]
[EDIT: 3 to 5 of our best past emails, or the topic that holds them.]
[EDIT: Banned phrases, e.g. "hope this finds you well", "quick question", "circle back".]
[EDIT: What we sell, and the problems it solves, in 3 lines.]

Steps:
1. Read the voice guide, approved claims and best past emails.
2. Pull each prospect's role and CRM history: past emails, meetings, open or lost deals.
3. Search the web for a trigger in the last [EDIT: 90] days: news, job posts, a leadership change, a new market, earnings.
4. Pick the one trigger most linked to what we sell. If none links, stop for this prospect.
5. Draft the email: a subject, 3 to 5 sentences, one clear ask.

Output, per prospect:
- Trigger: one line, dated, with its source link
- Subject and email body
- Why this trigger: one line for the rep to check
- Or "No good reason found", with what you searched

Rules:
- One fact per email, cited. No invented news or claims.
- Follow the voice guide and the banned phrase list. Keep each email under [EDIT: 90] words.
- If CRM history shows a past conversation, say so and don't write it as a first touch.
- Never send. The rep edits and sends each draft.
- No personal emails or phone numbers in the output.
```

See also: Cold Call Prep (A11), which does the same trigger research for phone calls; for prospects who get both an email and a call, run one and reuse its trigger.

Gaps: the voice match is only as good as the past emails provided. Web search allows 5 searches per turn, so keep each run to a short list.

Status: Ready — works with web search, modeled CRM data or Salesforce, and the Notion catalog connector.

## Cold Call Prep

One agent that turns a call list into call sheets, warmest first; a weekday routine has them ready before the call block. Library type: Agent (A11).

| Setting | Value |
| --- | --- |
| Name | Cold Call Prep |
| Description | A call sheet per prospect: why now, opener, questions, objections, which number to try |
| Tools | Web search; Salesforce connector (contacts, last activity, call outcomes) or Query data ([EDIT: prospects topic]); Create / Write to CSV table (call_sheets, optional) |
| LLM settings | Thinking: medium; max steps 40; max duration 15 min |
| Run it | "Run Cold Call Prep for my call list" or paste up to 20 names and companies |
| Routine | Schedule, weekdays [EDIT: 7:30 AM], Run as Cold Call Prep. Deliver by email to the rep. Personalized routine so each rep gets their own list. |
| First test | Sheets for one rep's next 20 calls; the rep marks which sheets helped and which openers started a real conversation |
| Measure | Calls made per scheduled block, before and after; share of calls that become real conversations |

Instructions:

```markdown
Goal: Prepare a short call sheet for each prospect on the list so the rep picks up the phone ready.

Inputs: a list of up to 20 prospects (name, company), or [EDIT: the saved view or report that holds each rep's call list].
[EDIT: What we sell, in 2 sentences, and the claims reps may make.]

Steps:
1. For each prospect, pull title, company, last activity and past call outcomes from @Salesforce.
2. Search the web for one reason to call, dated in the last [EDIT: 60] days. Look for a launch, a hire, a job post, funding or a new leader.
3. Rank the list: prospects who replied, met or opened recently first, then by how recent the reason is.
4. Write one sheet per prospect.

Output, one sheet per prospect:
- Why now: one line, dated, with its source link
- Opener: 2 sentences that name the reason
- Two discovery questions for their role
- Two likely objections, each with a one-line answer
- Number to try: which phone field to dial first and when it was last updated

Rules:
- No invented news. A prospect with no sourced reason goes in a "No reason found" list at the end, not on a sheet.
- Every fact carries a source link and date, or the CRM record it came from.
- Never call, email or update the CRM. The rep does.
- Don't paste phone numbers or personal emails into the output; name the field.
- Each sheet fits on one screen.
```

See also: Personalized Outreach Writer (A10), the email version of this research; reuse its trigger for prospects you both email and call.

Gaps: call outcomes only help if the dialer logs them to the CRM or a modeled table. Turning post-call notes into a follow-up is its own template (Call Notes to CRM, A18).

Status: Ready — works with web search and Salesforce or a modeled prospects topic.

## Same-Day Event Follow-up

One agent turns each event day's attendee list and booth notes into personal follow-up drafts that evening. Reps approve every draft before it goes out. Library type: Workflow (A12).

| Setting | Value |
| --- | --- |
| Name | Same-Day Event Follow-up |
| Description | A follow-up draft per booth conversation that references what was discussed, plus one relevant resource |
| Tools | Query data ([EDIT: event_leads table uploaded each event day]); Salesforce connector (find contact, find lead, get account) or Query data ([EDIT: CRM contacts topic]); Web search; Create / Write to CSV table (event_followups); Add input column (Rep decision) |
| LLM settings | Thinking: medium; max steps 30; max duration 15 min |
| Run it | Upload the day's attendee export and booth notes as a table, then "Run Same-Day Event Follow-up for [event name]" |
| Routine | Schedule, [EDIT: 6:00 PM] on [EDIT: each event date], Run as Same-Day Event Follow-up. Slack to [EDIT: #events channel]. |
| First test | One event's list, with every draft approved by a rep |
| Measure | Hours from event to first touch; reply rate against the last comparable event |

Table event_followups: event, scanned_on, person, company, owner, crm_match (Contact / Lead / Account / None), notes_summary, draft, resource, flags (Customer / Open deal / No notes), Rep decision (input column: Sent as is / Edited and sent / Skip).

Instructions:

```markdown
Goal: Have a personal follow-up draft ready for every booth conversation on the same day.

Inputs: today's rows in @event_leads [EDIT: the uploaded attendee export and booth notes].
[EDIT: Event name, date and booth theme.]
[EDIT: Resources to offer, each with a one-line description and link.]
[EDIT: Who owns follow-up: the rep who scanned, or the account owner.]

Steps:
1. Pull today's attendees and their booth notes.
2. Match each person to their company and any CRM contact, lead or account. Note the owner and open deals.
3. If the notes are blank, find one dated public fact about the company with a web search.
4. Pick the one resource that best fits what was discussed.
5. Draft a short follow-up: name the event, reference the conversation, offer the resource, propose one next step.
6. Write each draft to @event_followups.

Output: the event_followups table, and a Slack post with draft counts per owner and a link to the table.

Rules:
- Only reference what's in the booth notes. Don't invent what was discussed.
- People with no notes get a shorter draft and the "No notes" flag.
- Public facts carry a source link and date.
- Current customers and open deals go to the account owner, flagged at the top.
- Never send. A rep approves or edits each draft.
- No personal emails or phone numbers in the table, the drafts or the Slack post.
```

See also: Inbound Lead Response (A06) for everyday form fills, demo requests and referrals; skip attendees who already have a row in inbound_drafts.

Gaps: Omni has no upload trigger yet, so the routine runs at a set time on event days. Someone must upload the scanner export before it runs.

Status: Ready — works with an uploaded attendee table, Salesforce or modeled CRM data, and web search.

## Meeting & Demo Follow-through

Two agents share one demo tracker: a morning agent drafts reminders, and an evening agent checks each finished demo for a next step. Library type: Workflow (A13).

| Setting | Meeting & Demo Follow-through: Demo Reminders | Meeting & Demo Follow-through: Demo Next-Step Check |
| --- | --- | --- |
| Job | Draft a reminder for each upcoming demo that names what the buyer asked to see; flag unconfirmed bookings | Record each finished demo's next step, open questions and who else should join; draft a recap or reschedule note when needed |
| Tools | Custom connector to [EDIT: calendar or booking tool] (list events, booking-form answers); Salesforce connector (get opportunity) or Query data ([EDIT: opportunities topic]); Web search; Create / Write to CSV table (demo_tracker) | Custom connector to [EDIT: call recorder] (get transcript) or Query data ([EDIT: call notes topic]); Query data (demo_tracker, [EDIT: email activity topic]); Create / Write to CSV table (demo_tracker); Add input column (Rep decision) |
| LLM settings | Thinking: low; max steps 20; max duration 10 min | Thinking: medium; max steps 30; max duration 15 min |
| Routine | Schedule, weekdays [EDIT: 7:00 AM], personalized email to each AE and SDR | Schedule, weekdays [EDIT: 6:00 PM], email to [EDIT: sales manager] |

Table demo_tracker: demo_id, account, owner, demo_time, asked_to_see, confirmed (Yes / No / Unknown), reminder_draft, status (Upcoming / Held / No-show / No notes), next_step, next_step_date, open_questions, others_to_join, last_buyer_reply, follow_up_type (Recap / Reschedule), follow_up_draft, Rep decision (input column: Sent / Edited and sent / Skip).

Instructions, Meeting & Demo Follow-through: Demo Reminders:

```markdown
Goal: Give every booked demo a reminder tied to what the buyer asked to see.

Inputs: demos booked for the next [EDIT: 2] business days from [EDIT: @calendar connector], owned by the person running this routine.
[EDIT: How to spot a demo, e.g. event title contains "Demo", or the booking form name.]
[EDIT: How a buyer confirms, e.g. accepted the invite.]

Steps:
1. Pull upcoming demos with booking-form answers and invite status.
2. Match each to its CRM opportunity and account.
3. Add one dated public fact about the company, if useful, from a web search.
4. Draft a short reminder that names what the buyer asked to see and the time.
5. Mark bookings the buyer hasn't accepted as unconfirmed.
6. Write each demo to @demo_tracker.

Output, per rep: upcoming demos with reminder drafts. Unconfirmed bookings go at the top, with a suggested personal check.

Rules:
- Quote what the buyer asked to see from the booking form. If it's blank, say so.
- Web facts carry a source link and date.
- Never send a reminder. The rep edits and sends.
- No personal emails or phone numbers.
```

Instructions, Meeting & Demo Follow-through: Demo Next-Step Check:

```markdown
Goal: Check every finished demo for a dated next step, and catch no-shows and buyers who go quiet.

Inputs: rows in @demo_tracker from today and the last [EDIT: 10] business days.
[EDIT: What counts as a next step, e.g. a dated meeting, trial start or proposal review.]
[EDIT: Quiet means no buyer reply for 7 days.]

Steps:
1. For today's demos, read the transcript or call notes. With neither, mark status No notes and list the demo in the email so the owner adds notes.
2. Record the agreed next step and its date, open questions, and anyone the buyer said should join.
3. No dated next step: draft a recap that proposes one.
4. No-show shown by the recorder or by [EDIT: the meeting status field]: draft a same-day reschedule note.
5. For earlier demos, check email activity. If the buyer has gone quiet, draft a short recap with the open questions.
6. Update each row in @demo_tracker.

Output: an email to the sales manager listing demos without a dated next step, no-shows and quiet buyers, by owner. Drafts wait in demo_tracker for reps.

Rules:
- The next step and its date come from the transcript or notes, quoted with the call date. Never invent one.
- Never send a draft or update the CRM. Reps edit and send.
- No personal emails or phone numbers.
```

First test: the next 30 demos booked by one team, with every reminder and recap approved by the rep. Add a daily list of demos that ended without a next step. Measure: show rate for booked demos, before and after; share of completed demos that end with a dated next step.

See also: Call Notes to CRM (A18), which drafts the internal CRM note for every call; if both run, have Demo Next-Step Check take next steps from call_notes instead of reading the transcript again.

Gaps: Omni has no booking trigger yet, so reminders come from a daily check. Bookings and booking-form answers need a calendar custom connector; transcripts can come from a connector or a modeled table.

Status: Needs connector — a custom connector to the calendar or booking tool (the call recorder connector is optional if call notes are modeled).

## Lead Revival

One agent reviews lost and stalled leads each month and finds those whose reason for waiting may have changed. Reps get dated evidence and an opener. Library type: Agent (A14).

| Setting | Value |
| --- | --- |
| Name | Lead Revival |
| Description | A short ranked list of old leads worth reopening, each with the old reason, new dated evidence and an opener |
| Tools | Query data ([EDIT: leads and opportunities topic], [EDIT: activities and notes topic]) or Salesforce connector (list opportunities, get opportunity, list activities); Web search; Create / Write to CSV table (revival_list); Add input column (Rep decision); Custom connector to [EDIT: email tool] (optional, past threads) |
| LLM settings | Thinking: high; max steps 40; max duration 20 min |
| Run it | "Run Lead Revival for [team] on leads lost in [period]" |
| Routine | Schedule, [EDIT: first Monday of each month, 8:00 AM], Run as Lead Revival. Email to [EDIT: SDR manager]. |
| First test | A one-time review of one team's leads lost last year: the 25 most promising, each with old reason and new evidence. The reps who owned them check it. |
| Measure | Reply and meeting rate on reopened leads against new cold leads; pipeline created from leads that had been closed or stalled |

Table revival_list: reviewed_on, record_id, account, owner, old_conversation_summary, old_reason (quoted), old_reason_date, revisit_date, change_found, change_date, change_source, unknowns, opener, rank, Rep decision (input column: Reopen / Not yet / Skip).

Instructions:

```markdown
Goal: Find old leads where the reason they weren't ready may have changed, and give the rep a dated reason to reopen.

Inputs: leads and opportunities closed lost or stalled [EDIT: 3 to 18 months ago], [EDIT: for one team].
[EDIT: Stalled means an open lead with no activity for 60 days.]
[EDIT: Loss reasons to skip, e.g. "Bad fit", "Do not contact".]

Steps:
1. Pull lost and stalled records with loss reason, notes, last activity and any revisit date. Read past email threads from [EDIT: @email tool connector], if connected.
2. For each, record why they weren't ready and any date they gave. Quote the note.
3. Rank by how likely the reason has resolved: a revisit date that has arrived, or "budget next year" once that year has started.
4. For the top [EDIT: 40], search the web for changes since the loss: a new leader, funding, hiring in the relevant team, an acquisition.
5. Keep the [EDIT: 25] with the strongest dated change.
6. Write an opener that picks up the old conversation and names the change.
7. Write each to @revival_list.

Output, per lead: account, owner, old conversation in 2 lines, old reason (quoted, dated), what changed (dated, with source), what's still unknown, opener and rank.

Rules:
- Every change carries a source link and a date after the loss date. No change found means the lead stays off the list.
- Skip anyone who asked not to be contacted, and accounts with an open deal.
- Never contact anyone or reopen records. Reps choose in the Rep decision column.
- No personal emails or phone numbers.
```

Gaps: loss reasons are often blank or vague, which limits ranking. Past email threads need an email connector or modeled email data.

Status: Ready — works with modeled CRM history or Salesforce plus web search; the email connector is optional.

## Hot Reply & Intro Router

One agent labels new replies and intro offers, proposes an owner and a deadline, and lists anything past due until someone answers. A manager approves any change of owner. Library type: Workflow (A15).

| Setting | Value |
| --- | --- |
| Name | Hot Reply & Intro Router |
| Description | Labels new replies and intro offers, proposes an owner and a deadline, and lists them until answered |
| Tools | Query data ([EDIT: replies topic]) or Custom connector to [EDIT: shared inbox or sequencer] (list replies); Salesforce connector (get account owner) or Query data ([EDIT: CRM accounts topic]); Custom connector to [EDIT: team chat] (optional, read chosen channels); Query data (hot_replies); Create / Write to CSV table (hot_replies); Add input column (Status) |
| LLM settings | Thinking: low; max steps 20; max duration 10 min |
| Run it | "Run Hot Reply & Intro Router on today's replies" |
| Routine | Condition mode, checked hourly on weekdays [EDIT: 8 AM to 6 PM], Run as Hot Reply & Intro Router. Condition: "[EDIT: the replies topic] has new replies since the last check". Deliver by Slack to [EDIT: #sales-hot-replies]. With replies only in a connector, use Schedule mode, hourly, instead. |
| First test | Two weeks of one team's shared inbox and one busy chat channel. A daily list of hot replies and intro offers with suggested owners, which the manager assigns by hand. |
| Measure | Hours from an interested reply or intro offer to the first response; hot items still unanswered past their deadline |

Table hot_replies: received_at, account, contact, channel (Inbox / Sequencer / Chat), label, proposed_owner, backup, deadline, intro_note_draft, Status (input column: Answered / Reassigned / Ignore).

Instructions:

```markdown
Goal: Make sure every interested reply and intro offer has an owner and gets answered on time.

Inputs: replies received since the last run, from [EDIT: @Query data replies topic or @shared inbox connector].
[EDIT: Chat channels to watch for intro offers, if @team chat connector is added.]
[EDIT: Deadlines: interested reply 4 business hours; intro offer 1 business day.]
[EDIT: Backup owner for each rep: <map>.]

Steps:
1. Label each new reply or message: Interested, Intro offer, Question, Not interested, or Auto-reply.
2. For Interested, Intro offer and Question, find the account owner in @Salesforce connector.
3. If the owner's auto-reply says they're away, propose their backup. The manager approves it.
4. For each Intro offer, draft a short note the teammate can forward to make the introduction.
5. Set the deadline and write the row to @hot_replies. Skip replies already there.
6. List open rows in hot_replies past their deadline.

Output: a Slack message with rows past deadline first, then new hot items. Each line: label, account, proposed owner, deadline, and when the reply came in.

Rules:
- Every item names the reply or message it came from and its received time.
- Leave out anything you can't tie to a reply. Don't guess an owner; write "owner not found".
- Never reply to the prospect or send the intro note. A person does.
- Never reassign automatically; a manager approves any change of owner in the Status column.
- No personal emails or phone numbers.
```

See also: Inbound Lead Response (A06) for new form fills, demo requests and referral forms; send those there instead of labeling them here. Campaign Audience Guard (A09), which handles the Not interested and opt-out replies this template leaves unrouted.

Gaps: no webhook trigger yet (Omni lists it as coming soon), so the fastest check is hourly. There is no catalog connector for inboxes, sequencers or chat, so replies need a modeled table or a custom connector.

Status: Ready — works once replies are modeled; otherwise needs a custom connector to the shared inbox or sequencer.

## Deliverability Watch

One agent checks every sending domain and mailbox daily and sends the ops owner a ranked fix list. Pausing a mailbox or campaign stays a human decision. Library type: Workflow (A16).

| Setting | Value |
| --- | --- |
| Name | Deliverability Watch |
| Description | Daily sender health: authentication records, blocklists, volume, bounces, complaints and reply drops per mailbox, with a ranked fix list |
| Tools | Custom connector to [EDIT: DNS and blocklist checker] (SPF, DKIM and DMARC lookups; blocklist status); Query data ([EDIT: sending activity topic], [EDIT: inbox placement results, if the team runs tests]); Custom connector to [EDIT: sequencer] (optional, live templates); Create / Write to CSV table (sender_health) |
| LLM settings | Thinking: medium; max steps 30; max duration 15 min |
| Run it | "Run Deliverability Watch for all sending domains" |
| Routine | Schedule, daily [EDIT: 6:00 AM], Run as Deliverability Watch. Email to [EDIT: marketing or sales ops owner]. |
| First test | A one-time health report on every sending domain and mailbox, each problem marked confirmed or suspected. Review it with whoever manages email settings. |
| Measure | Share of test emails reaching the inbox, before and after fixes; reply rate per mailbox over the same period |

Table sender_health: checked_on, domain, mailbox_label, spf, dkim, dmarc, blocklisted (Yes / No), volume_7d, bounce_rate, complaint_rate, reply_rate, reply_change, template_issues, problem, status (Confirmed / Suspected), suggested_fix.

Instructions:

```markdown
Goal: Find the likely reasons sales emails land in spam, and give the owner a ranked list of fixes.

Inputs: [EDIT: list of sending domains and mailboxes].
[EDIT: Thresholds: bounce rate over 3%, complaint rate over 0.1%, reply drop over 50% week on week.]

Steps:
1. For each domain, check SPF, DKIM and DMARC records and blocklist status with [EDIT: @DNS checker connector].
2. Pull the last [EDIT: 14] days of volume, bounces, complaints and replies per mailbox.
3. Compare each mailbox with its own average. Flag sudden volume jumps and reply drops.
4. If templates are connected, scan live templates for tracking links, images and link shorteners.
5. Add inbox placement results, if the team runs tests.
6. Write one row per mailbox to @sender_health.
7. Rank fixes: failing authentication and blocklists first, then complaints, then volume, then template content.

Output: an email with the ranked fix list. Each item: domain or mailbox, problem, Confirmed or Suspected, evidence with date, suggested fix, and who usually fixes it.

Rules:
- Confirmed needs a record lookup or a metric. A pattern alone is Suspected.
- Every item carries its check date and data source.
- Never pause a mailbox or campaign, or change DNS. Recommend only.
- Name mailboxes by their label in the sending tool, not the full address. No personal emails or phone numbers.
```

Gaps: Omni's web search can't read DNS records or blocklists, so this needs a checker connector. Inbox placement data only exists if the team already runs tests.

Status: Needs connector — a custom connector to a DNS and blocklist checker; sending activity must also be modeled.

## Outreach Effectiveness Dataset

Two agents: a weekly builder links each email, call and message to what followed, and a monthly agent ranks messages by useful conversations. Library type: Dataset (A17).

| Setting | Outreach Effectiveness Dataset: Outcomes Builder | Outreach Effectiveness Dataset: Monthly Message Ranking |
| --- | --- | --- |
| Job | Link each touch to replies, meetings and opportunities; label replies | Rank messages, steps, scripts, audiences and reps by useful conversations; flag high-open, low-reply templates |
| Tools | Query data ([EDIT: email activity topic], [EDIT: call logs topic], [EDIT: messages topic, if tracked], [EDIT: meetings topic], [EDIT: opportunities topic], outreach_outcomes); Create / Write to CSV table (outreach_outcomes); Add input column (Reviewer label) | Query data (outreach_outcomes) |
| LLM settings | Thinking: medium; max steps 30; max duration 20 min | Thinking: high; max steps 15; max duration 10 min |
| Routine | Schedule, Mondays [EDIT: 4:00 AM], no delivery | Schedule, [EDIT: first business day of each month, 9:00 AM], email to [EDIT: sales and marketing leaders group] |

Table outreach_outcomes: touch_id, touch_date, channel (Email / Call / Message), sequence, step, template_or_script, audience_segment, rep, opened (weak signal), replied, reply_id, reply_label (Interested / Objection / Referral / Not now / Auto-reply / Unclear), meeting_id, opportunity_id, useful_conversation (Yes / No), Reviewer label (input column: Agree / Disagree, with the correct label).

Instructions, Outreach Effectiveness Dataset: Outcomes Builder:

```markdown
Goal: Each week, link every outreach touch to what happened next.

Inputs: last week's touches from @Query data.
[EDIT: The agreed definition of a useful conversation, e.g. an Interested or Referral reply, or a meeting held within 30 days.]
[EDIT: Attribution window: 30 days.]
[EDIT: How to map contacts to audience segments.]

Steps:
1. Pull last week's emails, calls and messages with sequence, step, template or script, audience and rep.
2. For each touch, find any reply, meeting held or opportunity created within the window.
3. Label each reply: Interested, Objection, Referral, Not now, Auto-reply or Unclear.
4. Mark useful_conversation by the agreed definition.
5. Recheck touches from earlier weeks still inside the window, and update their outcomes.
6. Write rows to @outreach_outcomes.

Output: the updated outreach_outcomes table. No delivery.

Rules:
- Each outcome links to the record it came from, by reply, meeting or opportunity id, with its date.
- Opens are stored but never count as an outcome.
- When a reply is unclear, label it Unclear. Don't guess.
- Store labels and record ids only. No reply text, personal emails or phone numbers.
```

Instructions, Outreach Effectiveness Dataset: Monthly Message Ranking:

```markdown
Goal: Show which messages and calls start useful conversations, for the monthly sales and marketing review.

Inputs: last month's rows in @outreach_outcomes.
[EDIT: Minimum touches before a message is ranked: 50.]

Steps:
1. Compute useful conversations per hundred touches by template, sequence step, call script, audience and rep.
2. Rank the top and bottom [EDIT: 5] messages and scripts that meet the minimum.
3. Flag templates with opens above [EDIT: the team median] and replies below [EDIT: 1%].
4. Report how often reviewers agreed with reply labels, from the Reviewer label column.

Output: an email with the ranked lists, flagged templates and the label agreement rate. Each row shows touches, replies, meetings and useful conversations.

Rules:
- Every number names the date range and row count behind it.
- Say plainly that opens are a weak signal, since privacy features and security scanners inflate them.
- Leave out groups below the minimum.
- Don't change sequences or templates. Owners decide.
- No personal emails or phone numbers.
```

First test: one quarter of one team's outreach, linked to replies and meetings. Hand-check a sample of reply labels and list the best and worst messages. Measure: useful conversations per hundred touches, by message and channel; share of reply labels that reviewers agree with.

Gaps: email, call and CRM activity must already land in the warehouse and be modeled. Labeling a large reply volume may take several runs within the step limit.

Status: Ready — uses modeled data only, once email, call, meeting and CRM activity are modeled.

## Call Notes to CRM

Two agents share one notes table: one drafts a CRM note after each call, the other flags calls still missing one. Library type: Workflow (A18).

| Setting | Call Notes to CRM: Call Note Drafter | Call Notes to CRM: Missing Notes List |
| --- | --- | --- |
| Job | Draft a note per finished call: attendees, problems raised, agreements, next steps with owners and dates, open questions | List yesterday's external calls with no approved note, and drafts waiting for approval |
| Tools | Custom connector to [EDIT: call recorder] (list calls, get transcript) or Query data ([EDIT: transcripts topic]); Salesforce connector (find contact, get opportunity) or Query data ([EDIT: CRM topic]); Query data (call_notes); Create / Write to CSV table (call_notes); Add input column (Rep decision); Add input column (Rep edits) | Custom connector to [EDIT: calendar] (list events with external attendees) or Query data ([EDIT: meetings topic]); Query data (call_notes) |
| LLM settings | Thinking: medium; max steps 30; max duration 15 min | Thinking: low; max steps 10; max duration 5 min |
| Routine | Condition, checked hourly [EDIT: 9 AM to 7 PM weekdays]: "[EDIT: the transcripts topic] has calls finished since the last check", no delivery. With transcripts only in a connector, use Schedule mode, hourly, instead. | Schedule, weekdays [EDIT: 8:00 AM], personalized email to each rep |

Table call_notes: call_id, call_date, account, opportunity, rep, attendees (name, company, role), problems_raised, agreed, next_steps (owner, date), open_questions, source (Transcript / Rep note), drafted_at, Rep decision (input column: Approved / Edited / Wrong call), Rep edits (input column).

Instructions, Call Notes to CRM: Call Note Drafter:

```markdown
Goal: Turn each finished sales call into a short CRM note the rep can approve in a minute.

Inputs: calls finished since the last run, from [EDIT: @call recorder connector or the transcripts topic].
[EDIT: Where rep voice or text notes live, for calls with no recording.]
[EDIT: Your team's note format, if different from the one below.]

Steps:
1. Pull new transcripts or rep notes. Skip calls already in @call_notes.
2. Match each call to its CRM account, contacts and open opportunity.
3. Draft the note: attendees, problems raised, what was agreed, next steps with owner and date, and open questions.
4. Write the draft to @call_notes.

Output: one row per call in call_notes.

Rules:
- Every point comes from the transcript or rep note, with the call date. Leave out anything not said.
- A next step without an owner or date says "owner not set" or "no date agreed".
- Never write to the CRM. The rep approves each note, then [EDIT: pastes it into the opportunity].
- Keep each note under [EDIT: 200] words.
- No personal emails or phone numbers in the note.
```

Instructions, Call Notes to CRM: Missing Notes List:

```markdown
Goal: Make sure every external call has an approved note by the next day.

Inputs: yesterday's calendar meetings with external attendees for the person running this routine, and @call_notes.
[EDIT: Our internal email domains, to tell external meetings apart.]

Steps:
1. Pull yesterday's external meetings.
2. Match each to a row in call_notes.
3. List meetings with no draft, and drafts not yet approved.

Output: an email to each rep listing drafts waiting for approval and calls with no note, each with account and time.

Rules:
- Name meetings by account and time, taken from the calendar record.
- Don't approve or write notes. Reps do.
- No attendee emails or phone numbers.
```

First test: drafted notes for one team's calls over two weeks, kept outside the CRM. Compare them with what reps would have written, and check for errors and gaps. Measure: share of external calls with an approved note by the next day; share of drafts approved with no or light edits.

See also: Meeting & Demo Follow-through (A13), which adds pre-demo reminders and recap or reschedule drafts to the buyer for demos, on top of the internal note.

Gaps: Omni can't trigger when a call ends, so drafts arrive within the hour. Saving approved notes to the CRM is a manual step in version one.

Status: Ready — works once transcripts and calendar meetings are modeled; otherwise needs call recorder and calendar custom connectors.

## Win-Loss Pattern Finder

One agent reads won and lost deals monthly and finds the objections behind repeat losses to the same competitor. Each pattern gets a proposed change and a named owner. Library type: Agent (A21).

| Setting | Value |
| --- | --- |
| Name | Win-Loss Pattern Finder |
| Description | A monthly report of repeat objections behind losses, with quotes, how won deals answered them, and a proposed change per pattern |
| Tools | Query data ([EDIT: closed opportunities topic], [EDIT: loss reasons and notes topic], winloss_patterns); Custom connector to [EDIT: call recorder] (optional, search transcripts); Web search (competitor public pages); Create / Write to CSV table (winloss_patterns); Add input column (Owner decision) |
| LLM settings | Thinking: high; max steps 40; max duration 20 min |
| Run it | "Run Win-Loss Pattern Finder for deals lost to [competitor] in the last two quarters" |
| Routine | Schedule, monthly on [EDIT: the 2nd business day, 9:00 AM], Run as Win-Loss Pattern Finder. Email to [EDIT: product marketing and sales leadership group]. |
| First test | Two quarters of deals lost to one main competitor, read against won deals. Sales leaders check the top three repeat objections and their quotes. |
| Measure | Deals lost to the same objection, quarter over quarter; share of proposed changes owners accept and put into the pitch or plan |

Table winloss_patterns: report_month, objection, competitor, deal_ids, quotes (with deal and date), won_deal_answers, unknowns, proposed_change, change_type (Pitch / Plan / Pricing / Product), owner, trend, Owner decision (input column: Accept / Reject / Need more evidence).

Instructions:

```markdown
Goal: Find the objections behind repeat losses, show the evidence, and propose a change for a named owner.

Inputs: deals closed in [EDIT: the last 6 months], won and lost, from @Query data.
[EDIT: Main competitors to track.]
[EDIT: Owners by change type, e.g. pitch to the enablement lead, pricing to RevOps, product gaps to the product lead.]
Last month's rows in @winloss_patterns.

Steps:
1. Pull closed deals with loss reason, winning competitor and notes. Add transcripts from [EDIT: @call recorder connector], if connected.
2. For each lost deal, list the objections raised, each with a short quote and its date.
3. Group repeat objections by competitor. Keep groups with at least [EDIT: 3] deals.
4. For each group, find won deals where the same objection came up, and note how it was answered.
5. Check the competitor's public pages for the claim behind the objection, with the page date.
6. Propose one change per pattern and name its owner.
7. Compare with last month's patterns: is the count rising or falling, and was an accepted change in place?
8. Write each pattern to @winloss_patterns.

Output, per pattern: objection, competitor, deals affected, dated quotes, how won deals answered it, unknowns, proposed change, owner, and trend.

Rules:
- Every quote names its deal and date. Leave out objections you can't quote or source.
- A loss reason picked from a dropdown, with nothing else, is weak evidence. Say so.
- Don't change the pitch, the CRM or any record. Owners accept or reject in the Owner decision column.
- Name buyers by role, not name. No personal emails or phone numbers.
```

See also: Competitor Watch (A20); if it runs, read competitor_log for verified claims instead of checking competitor pages again in step 5.

Gaps: patterns are thin where loss reasons and notes are sparse. Transcripts need a call recorder connector or a modeled transcripts table.

Status: Ready — runs on modeled closed deals and notes plus web search; the call recorder connector is optional.
