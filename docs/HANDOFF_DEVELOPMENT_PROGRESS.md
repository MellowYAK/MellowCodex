# MellowCodex Handoff Development Progress

**Updated:** 2026-12-04 (Asia/Jerusalem)

## מטרת המשימה
לתקן את Handoff המרכזי ב־MellowCodex כך שצ׳אט חדש שקיבל העברה מורשית יקבל בעלות על המשימה והקבצים, ימשיך לעבוד עם אותם מזהים והיסטוריה, ולא יעקוף כתיבות פעילות.

## גבולות המשימה
- מותר: שינוי מינימלי ב־MellowCodex וב־MellowGuard או SelfDevelop רק אם נדרש ישירות להשלמה.
- מחוץ להיקף: MellowYak, פרויקטי מוצר אחרים, הרחבות מוצר, בדיקות מערכת מלאות ושכתוב ארכיטקטוני.
- אין ליצור snapshots או candidates נוספים; להשתמש ב־candidate הקיים אם מסלול זה נשאר אפשרי.

## תוכנית ומצב
1. תיקון מרכזי להעברת בעלות, תיאום נעילות קבצים ו־idempotency — DONE והופעל.
2. אימות ממוקד אחד להעברה והמשך עבודה בין שני צ׳אטים — DONE.
3. הפעלה באמצעות מנגנון העדכון המורשה — DONE: Guard דיווח `ACTIVE_VERIFIED`.
4. Commit ו־Push למאגר MellowCodex — DONE לאחר אימות `origin/main`.

## פעולות שבוצעו
- מיפוי קודם מאשר שה־MCP מפרסם backend קשיח `hub` / `project_index`, עם הוראות ספציפיות ל־YAK; מסלולי prepare/accept עוברים דרך `hub/task_handoff.py` ו־`hub/conversations.py`.
- זוהו הגנות קיימות מפני כתיבה פעילה ופעולות ממתינות, וכן שמירת מזהי המשימות והיסטוריה בהעברה.
- נוצרו כמה snapshots מבודדים בשל טעות בתהליך SelfDevelop; לא שונו בהם קבצים. אין ליצור נוספים.
- ה־candidate הקיים `f845ef3abbd5463ba89a0141e7f8a57f` עודכן ל־revision 3: ב־`hub/task_handoff.py` הוסר הקישור הישיר ל־YAK, נוסף חוזה למתאם שמעביר משימות ותביעות קבצים אטומית, אימות בעלות היעד ו־rollback לכשל. קובץ בדיקות הקבלה הוחזר למצב המקורי.
- בדיקות `tests/test_task_handoff.py` עברו 3/3 על revision 3. בדיקת שני צ׳אטים ממוקדת נפרדת עברה: משימה וקובץ עברו לבעלות היעד, חזרה אידמפוטנטית הצליחה, ותביעת קובץ ישנה נדחתה.
- `candidate_repair` נכשל עקב חריגה ממגבלת הקשר (מעל 60 KB), גם כשהצמצום היה לקובץ `hub/task_handoff.py` בלבד. לא בוצע שינוי קוד.

## פעולה נוכחית
העבודה הושלמה; אימות מצב Git לאחר Push.

## פעולה הבאה
אין פעולה נוספת במסגרת המשימה.

## חסמים
- החסם הפעיל הוסר: המשימה הישנה הסתיימה ב־`cancelled` לפי אישור המשתמש, לאחר שפעולת הקריאה האחרונה הושלמה. ה־Candidate נשמר ב־revision 3.
- Guard החזיר את העדכון הראשון `b3710f912f7a43fcb944d0ace50210c7` ל־`ROLLED_BACK`. אותו Candidate מוכן מחדש ללא בנייה או בדיקות נוספות כעדכון `94f7ae510ae14e908378e70a3658be66`; ההפעלה הסתיימה ב־`ACTIVE_VERIFIED` ושני הפורטים 8876 ו־8897 מאזינים. Hash הקובץ הפעיל תואם ל־Candidate: `5790be2f32eb9fc6768ea4a02e3502ffb08930fb7b971ab44c9ce1563deb05fb`.
- **חסם שנותר:** ה־Candidate אינו קשור ל־`objective_run`; מסלול ההתאוששות הרשמי דורש רשומה קיימת ו־`waiting_review`. משימת ה־step עדיין פעילה.
- **סיבה ידועה:** הרשומה נוצרת רק ב־`authorize_objective`; יצירת Candidate מתוך step אינה יוצרת אותה. קריאות patch קודמות נדחו גם משום שהן שלחו `base_sha256` במקום השדה הנדרש `base_hash`.
- **התקדמות:** `candidate_patch` עם `base_hash` הצליח; בדיקות Handoff הקיימות עברו 3/3 על revision 1. נדרש עדיין אימות חדש של בעלות קבצים והמשך עבודה לפני הפעלה.
- **חסם הפעלה:** Guard מחייב משימות לא פעילות. משימת SelfDevelop הישנה נשארה `running` וממשיכה בלולאת `candidate_read`, אף שה־Candidate revision 3 כבר נבדק והעדכון הוכן. ביטולה נאסר בהוראת המשתמש הקודמת.
- **תוצאת ניסיון ההפעלה:** Guard החזיר `RECOVERY_REQUIRED`, עם השגיאה `Active tasks; update refused`. לא בוצעה הפעלה מאומתת; יש להשתמש ב־recovery לאחר שהמשימה אינה פעילה.

## החלטות
- תיאום פרויקטים יהיה דרך ממשק גנרי מרכזי של MellowCodex; אין לייבא קוד מפרויקטים חיצוניים.
- לא משנים Guard כרגע: טרם הוכח שהוא חוסם את תיקון הקוד; ההפעלה תעבור דרך Guard המורשה.
- אין להסיר גדרות כתיבה פעילה. Idempotency בהעברה חוזרת חייבת לוודא שהיעד עדיין הבעלים.

## Git
- מאגר: `E:\AI\repos\local-agent-hub`
- ענף: `main`
- בסיס מקומי/מרוחק מאומת: `69f349a689f47a0f4c4003b273c4a184a0c0ce0c` (push קודם הצליח).
- שינויי קוד חדשים: `hub/task_handoff.py` מתוך candidate revision 3; הקובץ הפעיל תואם ל־hash של ה־Candidate.
- הפעלה של הגרסה החדשה: Guard `ACTIVE_VERIFIED`, עדכון `94f7ae510ae14e908378e70a3658be66`.
- עדכון Guard: `b3710f912f7a43fcb944d0ace50210c7`, מצב `RECOVERY_REQUIRED`; נתיב יחיד `hub/task_handoff.py`. הפעלה נדחתה עקב משימה פעילה.

## היסטוריה קצרה
- 2026-12-04: מיפוי Handoff אושר; תוקן היקף המשימה ל־MellowCodex/MellowGuard בלבד.
- 2026-12-04: `candidate_repair` נכשל בשל מגבלת הקשר; הוחלט לעבור ל־patch ממוקד על candidate קיים.
- 2026-12-04: `candidate_patch` הצליח לאחר שימוש בשדה `base_hash`; בדיקות `tests/test_task_handoff.py` עברו 3/3. התיקון חלקי וטרם הופעל.
- 2026-12-04: נוספו אימות בעלות על תביעות קבצים ו־rollback; בדיקות הקבלה והתרחיש הממוקד עברו על revision 3. ההפעלה החלה.
- 2026-12-04: stage release הצליח; Guard הכין עדכון. ההפעלה ממתינה לסיום משימת SelfDevelop הישנה.
- 2026-12-04: המשימה הישנה בוטלה לפי אישור מפורש, בלי למחוק Candidate או היסטוריה. Guard ביצע recovery לעדכון הראשון; הכנה והפעלה מחדש מאותו Candidate revision 3 הסתיימו ב־`ACTIVE_VERIFIED`.

## עדכון אחרון
2026-12-04, Asia/Jerusalem.

## 2026-12-04 - Native Handoff and concurrent reads, revision 5

This entry supersedes earlier status statements. Scope: MellowCodex only. Prior published commits 4b1ec09 and b7a28a2 are preserved. No product repository changes.

- Native Handoff: reconcile obsolete prepared scopes by owner/revision; enforce current destination ownership on accepted retries; recheck project scope under transaction. Existing authorization and active/pending writer fences retained.
- SelfDevelop: repeated candidate read/diff/inspect/list evidence now reaches the existing progress guard instead of looping indefinitely.
- Concurrent reads: narrowly typed direct read_file/list_files lane (two slots), existing owner checks and durable action/review records retained. Shell, writes, desktop and model tasks retain serialization. Cancelling a read cannot stop the writer.
- Test runner: retain genuine Windows runtime environment variables needed for the protected owner identity probe while continuing to exclude application credentials/import overrides. No change to OwnerBroker permissions or identity checks. Previously failing unchanged test passed using the repaired candidate runner.
- Optional generic external adapter configuration is owner-approved and hash-bound; no adapter configuration was installed for a product project. External project ownership systems remain separate; native Hub transfer does not silently mutate their databases.
- Candidate 02cf4f249c184d7e8f4503490c30f56f revision 5. Final official focused suite: 18 passed, 27.82 seconds, evidence test-c7140f55bd614bf3849dee29c0a9584b.json. Earlier additional adapter fixture changes are in MellowCodex only. Guard activation 3c797aed2d624b7c98bb83fb6a67c1f2 ACTIVE_VERIFIED; earlier native update 89d1d73ca4344a4896ce677a5007f5ec ACTIVE_VERIFIED. Active source hashes matched candidate.
- Live local-service acceptance: handoff 145926ae9adc4a27bc016140ec114b57 accepted. Original QA task 0338f130b2024ade9e59d7aec75b0e77 and target continuation dab3e7f38d144a0095948ebc6a216199 both done and owned by destination; both tool_start events recorded direct_read lane while SelfDevelop held the normal executor. Source no longer owns task. Outer shell acceptance timed out after observed effects; reconciled without replay, read-only verification completed and reviewed. No real user task was transferred.
- Remaining integration boundary: the external ChatGPT connector tool inventory still does not expose task_handoff_prepare/accept/cancel. The live Hub path was tested using the existing local gateway facade, not external OAuth MCP tool invocation. Connector exposure and a real product-project transfer are not claimed verified. Reconnect/refresh the connector schema through its supported settings before the end-to-end external test; no authorization bypass.

## 2026-12-04 - Final external MCP acceptance

Supersedes the previous remaining connector integration boundary. The user refreshed the connector. All three native Handoff tools were exposed and called via the actual external MCP connector. QA prepare/cancel/reprepare/accept and idempotent retry succeeded; the same task 0338f130b2024ade9e59d7aec75b0e77 moved between the two QA chats and the source no longer owned it. Destination continued with a verified read. No existing user task or product repo was changed.

Final response-delivery fix: direct_action returns a bounded durable admission receipt immediately instead of awaiting expensive full task diagnostics. Candidate 82974652007643eea56d7faafc622131 revision 1, 15/15 focused tests passed (7.58 s; evidence test-4ac2cf5454114bad8b1974b19213f105.json). First update eb745d56de7d4a61a279e7890e21606b failed health checks and was restored to ROLLED_BACK after recovery; retry ba6fc1f859524dc6b3587ca5d3e9a3b2 reached ACTIVE_VERIFIED. Actual external direct_action returned durable_admission with task bca08c5a0665432fa4f3d90fee04a8ab, then get_task confirmed one successful read and task_review returned done. Source hashes verified against tested candidate. No additional changes to Guard, authorization or product projects. Scoped Handoff and direct-action repair acceptance complete; this is not a claim of unrestricted product-wide defect absence.
