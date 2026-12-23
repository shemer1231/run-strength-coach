# מאמן ריצה וכוח

- `src/index.html` - קוד המקור היחיד. `python3 src/build.py` בונה ממנו את `docs/` (דורש playwright).
- `docs/` - האפליקציה המוכנה להתקנה מ-Safari (GitHub Pages: branch main, folder /docs).
- `docs/updates.json` - הצעות לעדכון מחקרי, ממתינות לאישור באפליקציה.
- `iphone/` - פרויקט Xcode (Capacitor 8). העתיקי את `docs/` אל `iphone/www` בלי `sw.js`, ואז `npm install && npx cap sync ios`. לחתימה נדרש חשבון Apple Developer.

אין כאן נתונים אישיים. היומן נשמר רק בטלפון.

האפליקציה היא מאמן יומי: אין לוח אימונים, וכל אימון נקבע לפי הקודם והיעד.
