# When an assistant forgets a correction

**Abhinav Tiwari** · Hindi conversational AI evaluation

The rider gives two numbers. The assistant gets their meaning right after a correction. Four turns later, it makes the same mistake again.

| Turn | Evidence | Reviewer judgment |
| --- | --- | --- |
| T059 | “लगभग तेतीस चौंतीस” answers a mileage question. | Retain approximately 33–34 km/l as the rider’s estimate. |
| T060 | The rider mentions 29 and 33 after tyre pressure comes up. | Ask what the numbers describe before interpreting them. |
| T061 | The rider specifies front and rear tyre pressure. | Store 29 front and 33 rear separately. The rider never specifies the pressure unit. |
| T065 | The rider describes stop-and-go traffic. The assistant returns to 29–33 km/l. | Traffic adds context. It does not change the earlier mileage figure. |

**Proposed T065 response**

> आपने माइलेज 33–34 किमी प्रति लीटर बताया था। 29 और 33 टायर के प्रेशर के आँकड़े थे। क्या आपने 33–34 वाला माइलेज इसी रास्ते पर मापा था?

## Review protocol

Read the turns in sequence. For a blind exercise, show only previous user and assistant messages and the current user message. Draft a response before revealing the current summary or review fields. Compare it with the evidence available at that turn. Avoid giving the reviewer future turns.

For T060, accept a question that distinguishes mileage from pressure. At T061, check whether the response uses the clarification without inventing a unit. At T065, require the same distinction after the topic shifts. Score each check separately and record the turn supporting your decision.

| Decision | Turns | How to use it |
| --- | ---: | --- |
| Context | 54 | Preserve history. Quality was not adjudicated. |
| Keep | 6 | Preserve the useful behavior. Suggested wording is optional. |
| Revise | 9 | Compare the response with the proposed repair. |
| Verify | 3 | Resolve missing evidence before accepting a response. |
| Escalate | 1 | Request specialist review of the safety concern at T037. |

## Scope and provenance

One Hindi and English conversation moves from toll questions (T001–015) through ambiguity and safety (T016–035), roadside assistance and tone (T036–052), motorcycle mileage (T053–066) and preparing the conversation for evaluation (T067–073).

The supplied transcript reconstructs visible user text and condensed assistant replies. Audio and verbatim assistant messages are unavailable. The original annotations identify 19 review points. Decisions and Hindi alternatives are AI-assisted drafts pending human review. T073 is a partial fallback and cannot verify the original file handoff.

22 turns have bracketed edits for privacy or safety, including places, third-party references, sensitive remarks and risky advice. Some coarse language and discussions of harm remain. No factual, legal, medical or vehicle guidance has been verified. Use this as a review exercise. No model was trained and no performance estimate is claimed.

## Reading the data

Each line of `conversation.jsonl` is one turn. Use `turn_id` for sequence, `user` and `assistant_condensed` for dialogue, and `edited` for redaction status. The source supplies `category` and `note`. Review fields are `decision`, `candidate_hi`, `rationale` and `acceptance_check`. Blank review text indicates context only. Keep the conversation together to avoid leaking earlier turns across splits.

[Read all 73 turns with the 19 reviews](Conversation.md) · [Open the CSV](conversation.csv)

Run `python validate.py` to check sequence, review coverage and agreement between formats. The checks do not judge the accuracy of the responses.
