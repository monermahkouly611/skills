# Israel: legal frame and accessibility statement

Not legal advice. This is a working summary for drafting. Thresholds, exemptions and deadlines change, so tell the user to confirm with an accessibility expert or a lawyer before publishing, and point to the official texts (Nevo / gov.il / the Standards Institution of Israel).

## The legal frame (as of December 2026)
- **Law**: Equal Rights for Persons with Disabilities Law, 1998 (חוק שוויון זכויות לאנשים עם מוגבלות).
- **Regulations**: Equal Rights for Persons with Disabilities (Service Accessibility Adjustments) Regulations, 2013 (תקנות ... התאמות נגישות לשירות, התשע"ג-2013), Chapter on Internet services:
  - **35** definitions. The "Internet accessibility standard" is **IS 5568** (ת"י 5568) with all its parts, as amended from time to time.
  - **35A**: a website must meet IS 5568 at **level AA**.
  - **35B**: content produced by third parties.
  - **35C**: applications (apps).
  - **35D**: video content.
  - **35E**: **accessibility statement** (הצהרת נגישות).
  - **35F**: exemptions and reduced requirements (for example by business turnover, or for old content). Check whether the user's business qualifies, but don't promise an exemption.
- **IS 5568 part 1 (2023 edition)** adopts WCAG at level AA with Israeli adaptations. **Part 2** covers digital documents (PDF, Word). Downloadable documents on the site must be accessible too.
- Courts and companies treat WCAG 2.2 AA as current good practice. Meeting 2.2 also covers older versions of the standard.

## Contact and reporting channel
Users must be able to report accessibility problems to a named person. Publish:
- The contact person's or accessibility coordinator's **name**
- **Phone**
- **Email**
- A postal address, if relevant (a physical place of service)

Larger organizations must formally appoint an accessibility coordinator (רכז נגישות). Small businesses usually name the owner or an employee as the contact. Check the current threshold for the business with a lawyer instead of stating a number.

A general contact form is good practice and is required in some foreign jurisdictions. It must itself be accessible.

## What the statement should contain
1. Which standard and level. The law requires IS 5568 at level AA. This skill targets WCAG 2.2 **AAA**, so say AAA only where it was actually met, and list any AAA exceptions.
2. What was done: main adjustments (keyboard navigation, screen-reader support, contrast, text resizing, captions, accessible forms, RTL, and so on).
3. How it was checked: method, browsers and screen readers tested, and the date.
4. **Known limitations**: parts that are not yet accessible (third-party content, old PDFs, maps), and an accessible alternative for each (phone or email help).
5. Contact details for accessibility issues (above), and the expected response time.
6. **Date of the last update** of the statement.
7. For a physical business, a separate section on physical accessibility. Leave that to the user, since this skill covers digital accessibility only.

Link the statement from every page, usually in the footer ("הצהרת נגישות"), in the same place everywhere (3.2.6).

## Hebrew template
```markdown
# הצהרת נגישות

עודכן לאחרונה: [תאריך]

[שם העסק/הארגון] רואה חשיבות רבה במתן שירות שוויוני לכלל הלקוחות והגולשים, ובשיפור השירות הניתן לאנשים עם מוגבלות. אנו משקיעים מאמצים כדי ש[האתר / האפליקציה] [שם] יהיה נגיש, נוח וידידותי לשימוש לכולם.

## רמת הנגישות
[האתר / האפליקציה] הונגש בהתאם לתקנות שוויון זכויות לאנשים עם מוגבלות (התאמות נגישות לשירות), התשע"ג-2013, ולתקן הישראלי ת"י 5568 ברמה AA כנדרש בחוק. מעבר לכך, הנגשנו לפי הנחיות WCAG 2.2 של ארגון W3C ברמה AAA, הרמה הגבוהה ביותר[, למעט: ...].

[אם רמה AAA לא הושגה במלואה: "...ברמה AA, ובחלקים רבים גם ברמה AAA."]

## מה עשינו
- ניווט מלא באמצעות המקלדת, כולל קישור "דלג לתוכן הראשי" וסימון פוקוס ברור
- תמיכה בקוראי מסך (מבנה כותרות, תיאורי תמונות, תוויות לשדות וכפתורים)
- ניגודיות צבעים לפי התקן, ואפשרות להגדיל את הטקסט עד 200% בלי לאבד תוכן
- טפסים נגישים עם הודעות שגיאה ברורות
- תמיכה בכיוון ימין לשמאל ובשפות עברית, ערבית, אנגלית, רוסית, צרפתית וספרדית
- כיבוד הגדרת "הפחתת תנועה" במכשיר
- [כתוביות, תמלול ותרגום לשפת הסימנים הישראלית לסרטונים]
- ניגודיות מוגברת (7:1), ערכות צבעים לבחירה ואפשרות לעצור אנימציות
- ללא הגבלות זמן, ושמירת נתונים שהוזנו גם אחרי התחברות מחדש
- פירורי לחם, כותרת לכל אזור, וקישורים ברורים גם כשקוראים אותם לבד
- תקציר בשפה פשוטה לטקסטים ארוכים, מילון מונחים וניקוד במילים שעלולות להתפרש לא נכון
- התחברות בלי חידות ובלי זיהוי תמונות (מפתח גישה, קישור קסם או קוד חד-פעמי)

## איך בדקנו
הנגישות נבדקה בתאריך [תאריך] בדפדפנים [Chrome, Safari, Firefox, Edge], עם קוראי המסך [NVDA, VoiceOver, TalkBack], ובכלי בדיקה אוטומטיים.

## חלקים שעדיין אינם נגישים במלואם
- [למשל: מסמכי PDF ישנים, מפה של צד שלישי]. חלופה: ניתן לקבל את המידע בטלפון או במייל, בפרטים שבהמשך.
[אם אין: "לא ידוע לנו על חלקים שאינם נגישים. אם נתקלתם בבעיה, נשמח לשמוע."]

## פנייה בנושא נגישות
נתקלתם בבעיה? נשמח לשמוע ולתקן:
- איש קשר / רכז נגישות: [שם]
- טלפון: [מספר]
- דוא"ל: [כתובת]
נשתדל להשיב תוך [X] ימי עסקים.
```

## Other languages
Publish the statement in each language the site serves: Arabic, English, Russian, French and Spanish, using the same sections and facts as the Hebrew version. The sections are: Accessibility level (WCAG 2.2 AA, IS 5568), What we did, How we tested, Known limitations and alternatives, Contact (name, phone, email, response time), Last updated. For EU audiences, the statement should also mention EN 301 549 and give a feedback mechanism (a contact form).

## Honesty rule
Only list adjustments that you saw in the code or tested. If the audit found open issues, list them under the known limitations with a target fix date, or fix them before publishing. A statement that claims full compliance when there are open issues makes things worse in a dispute.
