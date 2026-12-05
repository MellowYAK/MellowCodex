# SelfDevelop 0.30.0 deployment status — 2026-12-05

- Candidate `9c082a1d603b4f9cadc5daf56059e9c4`, revision 1, retains 210 passing tests. Feedback code was not rebuilt.
- `hub/guardian/control_plane.py` now distinguishes version-only `pyproject.toml` changes from dependency/environment changes. Focused control-plane tests: 10 passed. `requirements.lock.txt` and substantive `pyproject.toml` changes still require a separate environment.
- The patch-worker release gate in `hub/guardian/service.py` now applies the same version-only rule; its focused acceptance test passed (1/1). This subsequent source change has not been separately activated in the running Hub process.
- Independent control-plane update `09a5b5b76a5742bb95c2a88117dcad56` reached `ACTIVE_VERIFIED`. Hub and MCP Gateway returned HTTP 200, and the active source reports 0.30.0.
- Source publication: PR #2 was merged into `main` as `17a12797c31101a520620b9e1855d03b5ea921fa`. The active working copy is recorded on `codex/selfdevelop-deployment`.
- The independent supervisor copies its own update code before stopping services. It can replace Hub, MCP, SelfDevelop and Execution Supervisor source while preserving old file copies for rollback. A focused isolated self-replacement and rollback test passed (1/1); live self-replacement was not exercised here.
- Guard source is now maintained in `guard_runtime/`. Its owner installer prepares a versioned release without changing the active pointer. An independent owner handover validates both releases and process receipts, uses the official stop/start scripts, journals transitions and can reconcile receipts only for absent PIDs and unoccupied ports. Release `0.1.1-b7d9e86eed069841` is active; an interrupted handover was recovered after exact process, gateway, signed relay and local TCP checks. Local Guard MCP returned HTTP 401 without credentials as expected. An authenticated external MCP tool call remains unverified.

Next work: prepare and atomically adopt a separate dependency environment, including an owner-authorized update of Guard's `hub_python` setting; run one end-to-end self-replacement cycle before claiming that all self-development components update autonomously. Guard handover rollback remains untested after a new service has partially started. A later Guard release `0.1.1-add6d2adcb8b0225` was only prepared; its handover refused an unverified old relay stop and the active release remained `0.1.1-b7d9e86eed069841`. The user closed MellowCodex during Guard maintenance; the Hub has not been restarted here.

## CONTINUE checkpoint — revision 1 — 2026-12-05 22:19:03 +02:00

- יעד: מחזור פיתוח, הכנה, פריסה, שחזור והמשך עצמאי של MellowCodex ורכיבי Guard, כולל שינויי תלויות; אין שינוי במנוע MellowYak.
- Worktree: E:\AI\worktrees\execution-supervisor-030; branch main; HEAD 4d2dddabfc5b1a51a6e9257fb34498bfac13d5ad; מצב Git נקי בתחילת ההמשך.
- Task/Candidate קיימים: SelfDevelop task ca088cd0df9a45ffa8c10e482b18e4c4; candidate 9c082a1d603b4f9cadc5daf56059e9c4 revision 1; update 09a5b5b76a5742bb95c2a88117dcad56 ACTIVE_VERIFIED. שיוך בעלות נוכחי: לא אומת בצ'אט זה; אין יצירת משימה חלופית.
- תנאי קבלה קבועים: (1) חוזה עדכון לקוד/קבצים/גרסה/תצורה/תלויות; (2) סביבת תלויות נפרדת, מעבר, זהות ושחזור; (3) תחזוקה של Hub/MCP/SelfDevelop/Supervisor/Guard ומנגנון הפריסה; (4) פריסה מורשית ואימות ריצה; (5) משוב זמין למשתמש; (6) Git ותיעוד. אף שלב כולל אינו DONE כעת.
- מצבים: חוזה קוד/גרסה IMPLEMENTED; סביבת תלויות PENDING; Guard handover IMPLEMENTED עם release פעיל קודם, תיקון relay נוסף טרם נפרס; פריסה מלאה PENDING; אימות מחזור מלא PENDING.
- שלב פעיל: IN_PROGRESS — אבחון delta של מסלול סביבה נפרדת וחיבור hub_python למסלול בעלים.
- פעולה נוכחית: קריאת הנהלים והקוד הרלוונטי, ולאחריה שינוי קוד ממוקד. פעולות שבוצעו עד כה ב־CONTINUE: קריאת AGENTS ומסמך מצב; קריאת שלושת הנהלים החלה אך פלט הקריאה המאוחדת נחתך ולכן קריאה מלאה עדיין נדרשת. אין בדיקות חדשות או פריסה חדשה.
- תקלות: ב־control_plane.py שינוי תלות נדחה כי אין סביבת הרצה מוכנה; Guard current.json מצביע ל־hub_python קבוע. פתרון נבחר: הכנת סביבה בלתי תלויה ומעבר בעלים מאומת עם rollback, ללא שינוי בסביבה הפעילה לפני אישור.
- פעולה מדויקת הבאה: להשלים קריאה ממוקדת של הנהלים שלא נקראו במלואם, לבדוק את מסלול stage/activate ואת מקור hub_python, ולעדכן את אותו קובץ לפני שינוי הקוד.
- קבצים ששונו ב־CONTINUE: docs/SELFDEVELOP_030_STATUS.md בלבד. Git commit/push לפרק זה: PENDING.

## CONTINUE checkpoint — revision 2

- עדכון אחרון: 2026-12-05 22:20:43 +02:00.
- מצב: שלב 1 IMPLEMENTED בחלקו; שלבים 2–5 PENDING. אין הכרזת DONE.
- שינוי בפועל: `hub/guardian/control_plane.py` מסווג כעת תוכן עדכון ל־added_file, code_or_config, version, environment, self_development ו־guard_release; הסיווג נרשם במניפסט ה־update בלי להחליש את שער התלויות. זהו חוזה מידע, לא מסלול התקנה חדש.
- אימות: `python -m pytest tests/test_control_plane_update.py -q --tb=short` — 11 passed, exit 0; נדרש כי שינוי הסיווג נוגע ל־stage קיים. לא הורצו 210 בדיקות המשוב.
- פריסה: לא בוצעה; MellowCodex נשאר סגור לפי בקשת המשתמש. Guard הפעיל נשאר `0.1.1-b7d9e86eed069841` לפי האימות הקודם.
- קבצים ששונו בפרק זה: `hub/guardian/control_plane.py`, `docs/SELFDEVELOP_030_STATUS.md`. Git: טרם commit/push.
- פעולה מדויקת הבאה: לממש הכנת venv נפרד רק לשינוי תלויות אמיתי, עם זהות lockfile ומעבר/שחזור ללא שינוי `hub_python` לפני אישור בעלים.

## CONTINUE checkpoint — revision 3

- עדכון אחרון: 2026-12-05 22:21:35 +02:00.
- קוד: `hub/guardian/control_plane.py` מוסיף `classify_changes` ושומר `kinds` במניפסט. `tests/test_control_plane_update.py` אומת גם עבור שינוי גרסה. השער שדוחה החלפת תלויות ללא סביבת הרצה נפרדת נשאר בתוקף.
- בדיקות: 11/11 ב־2.67 שניות עבור קובץ הבדיקות הממוקד, ואז 1/1 ב־0.25 שניות עבור טענת המניפסט שנוספה; exit 0. לא בוצעו בדיקות המשוב ההיסטוריות.
- קבצים ששונו בפרק זה: `hub/guardian/control_plane.py`, `tests/test_control_plane_update.py`, `CHANGELOG.md`, `VALIDATION.md`, קובץ מצב זה.
- מצב תנאי קבלה: חוזה תוכן עדכון IMPLEMENTED; הכנת סביבה נפרדת PENDING; owner hub_python PENDING; פריסה וקבלה חיה PENDING. אין DONE.
- פעולה מדויקת הבאה: לממש הכנת סביבת Python נפרדת על בסיס lockfile מאומת, ולאחריה לקשור את מעבר `hub_python` ואת השחזור ל־Guard owner handover.

## CONTINUE checkpoint — revision 4

- עדכון אחרון: 2026-12-05 22:24:18 +02:00.
- שלב פעיל: שלב 2 IN_PROGRESS. `stage` מכין סביבת Python נפרדת רק כאשר השתנו תלויות, באמצעות uv ו־lockfile בנתיב יומן העדכון, ורושם hash ל־lockfile ול־python.exe. `read` מאמת את הזהות. `activate` חוסם עד למסלול בעלים עבור `hub_python`, לפני עצירת שירותים.
- אימות: 12/12 בדיקות control-plane ממוקדות עברו (1.29 שניות לאחר תיקון preflight). בדיקת הסביבה משתמשת במתאם מבודד; לא בוצע build או switch חי של סביבה.
- קבצים ששונו: `hub/guardian/control_plane.py`, `tests/test_control_plane_update.py`, `CHANGELOG.md`, `VALIDATION.md`, קובץ זה.
- פריסה: לא בוצעה; MellowCodex נשאר סגור לפי בקשת המשתמש. אין לטעון שהחלפת סביבות הושלמה.
- פעולה מדויקת הבאה: לקשור את סביבת ה־Python המוכנה למעבר `hub_python` דרך Guard owner handover, להוסיף rollback מתואם, ואז לבצע מחזור קבלה חי יחיד.

## CONTINUE checkpoint — revision 5

- עדכון אחרון: 2026-12-05 22:35 +02:00. Worktree `E:\AI\worktrees\execution-supervisor-030`, branch `main`; המשימה והמועמד הם אלה הרשומים ברשומה 1.
- שלב פעיל: סביבת תלויות IN_PROGRESS; חוזה התוכן IMPLEMENTED; התקנה ושחזור חי PENDING. אין DONE.
- קוד: `hub/guardian/control_plane.py` בודק לפני עצירת השירותים שתצורת Guard בבעלות המשתמש מצביעה לסביבת Python שהוכנה, מזהה תהליכים שהופעלו בה, ומעביר את הנתיב להפעלה. בשחזור עקב כשל בריאות, המקור הישן מוחזר אך שירותים ישנים לא מופעלים כל עוד Guard מצביע לסביבה החדשה; המצב נשאר RECOVERY_REQUIRED עד להחזרת הגדרת הבעלים.
- בדיקה ממוקדת: `tests/test_control_plane_update.py` — 12/12 עברו עם מתאם שירות מדומה. לא נבדקה החלפה חיה או סביבת תלויות אמיתית.
- קבצים ששונו: `hub/guardian/control_plane.py`, `tests/test_control_plane_update.py`, `CHANGELOG.md`, `VALIDATION.md`, קובץ מצב זה.
- חסם מדויק: `guard_runtime/scripts/handover.ps1` מחליף גרסת Guard שלמה ולא מציע שינוי `hub_python` בלבד. חיבור בין handover בעלים לבין הפעלת העדכון עדיין חסר. אין להריץ מעבר חי עד שמסלול מורשה זה ישלים גם שחזור של ההגדרה הקודמת. MellowCodex סגור על פי החלטת המשתמש.
- הפעולה הבאה: לממש מעבר בעלים ממוקד ל־`hub_python` עם גיבוי ושחזור, לבדוק אותו בבדיקה ממוקדת, ואז לבצע פריסה וקבלה חיה אחת. Git publication לשינוי זה: PENDING.

## CONTINUE checkpoint — revision 6

- עדכון אחרון: 2026-12-05, Asia/Jerusalem. מצב: BLOCKED להפעלה/עצירה חיה; הפיתוח שפורסם ב־`150c27d` לא נפרס.
- ניסיון המשתמש ל־`stop.ps1` ו־`start.ps1` נכשל בשלב `hub.service_health.preflight`: `Port ownership unverified for guard; accepting_pids=[15884]; verified_pids=[]; no mutation performed`. אין לטעון שהשירותים נעצרו או הופעלו.
- ראיות קריאה בלבד: PID 15884 מאזין ב־127.0.0.1:8898 ונוצר ב־22:05:11; תהליך האב 14516 רשום ב־`C:\ProgramData\MellowGuard\state\process.json` כגרסת Guard `0.1.1-b7d9e86eed069841`. קריאת CIM רגילה אינה חושפת executable/command line של התהליכים האלה; `inventory()` מסתמך על נתונים אלה ולכן אינו יכול לאשר בעלות. Hub אינו רץ לפי פלט המשתמש; MCP Gateway PID 1736 רץ. אין אישור שה־Guard המשויך ל־PID המאזין ניתן לעצירה מהחשבון הנוכחי.
- החלטה: אין לאמץ PID לפי פורט או receipt בלבד, אין להרוג תהליך, אין לשנות הרשאות או רשומות בעלות. מסלול השחזור הרשמי של `stop.ps1` עבור התקנה elevated legacy מציין אתחול Windows מתפריט Start ולאחריו Start רגיל ללא Run as administrator. פעולה זו דורשת את המשתמש ואינה בוצעה כאן.
- פעולה הבאה: אחרי אתחול Windows על ידי המשתמש, לבדוק שה־PID הישן אינו מאזין, להפעיל MellowCodex Start כמשתמש רגיל, ולאמת ownership ו־health. לאחר שחרור החסם יש להשלים מסלול בעלים מורשה לשינוי `hub_python` ולהמשיך בפריסת התשתית.
