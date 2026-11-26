# বিষ্ণুপুর মনিরুল ইসলাম উচ্চ বিদ্যালয় — School Management System

**বিদ্যালয়:** বিষ্ণুপুর মনিরুল ইসলাম উচ্চ বিদ্যালয়  
**English:** Bishnupur Monirul Islam High School  
**EIIN:** ১২৫৬৭৭  
**ঠিকানা:** সাঁথিয়া, পাবনা, বাংলাদেশ  
**স্থাপিত:** ২০০৩  
**শ্রেণি:** ষষ্ঠ–দশম  
**প্ল্যাটফর্ম লক্ষ্য:** Android + Windows Desktop  
**ভাষা:** বাংলা UI; English নাম/তথ্য রাখার ক্ষেত্র আছে।

## সংস্করণ ১.০ Starter-এ অন্তর্ভুক্ত

- বিদ্যালয়ের নিজস্ব লোগো ও প্রোফাইল
- শিক্ষার্থী ভর্তি ও তালিকা
- শিক্ষক যোগ ও তালিকা
- শ্রেণি/শাখাভিত্তিক দৈনিক হাজিরা
- CQ, MCQ ও ব্যবহারিক নম্বর এন্ট্রি
- অর্ধবার্ষিক/বার্ষিকসহ পরীক্ষাভিত্তিক ফলাফল তালিকা
- ডিফল্ট গ্রেড স্কেল থেকে বিষয়ভিত্তিক Grade ও GPA গণনা
- PDF মার্কশিট (Noto Sans Bengali font asset সহ)
- সর্বোচ্চ ৮০ জনের শ্রেণি তালিকা Excel-এ export
- বেতন/ফি জমা, রসিদ নম্বর ও মোট আদায়ের হিসাব
- প্রথমবার Admin account তৈরি; Teacher ও Student account তৈরি
- Student login-এ নিজের রেকর্ডের ফলাফল দেখা ও PDF মার্কশিট
- SQLite local database; ইন্টারনেট ছাড়া স্থানীয় কাজ
- FastAPI server-এর প্রাথমিক student sync endpoint

## চালানোর নিয়ম

এই ZIP-এ Dart/Flutter source, assets ও server source আছে। Flutter SDK নিজে ইনস্টল করতে হবে।

### ১. Android ও Windows platform scaffold তৈরি

```bash
cd app
flutter create . --platforms=android,windows
flutter pub get
```

### ২. Android চালানো

```bash
flutter run -d android
```

### ৩. Windows desktop চালানো (Windows কম্পিউটারে)

```bash
flutter config --enable-windows-desktop
flutter run -d windows
```

### ৪. Backend API চালানো

```bash
cd server
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000
```

API health: `http://127.0.0.1:8000/health`  
API documentation: `http://127.0.0.1:8000/docs`

Android emulator থেকে development server-এ যেতে `SyncService.baseUrl`-এ `http://10.0.2.2:8000` দেওয়া আছে। বাস্তব ফোন/কম্পিউটারে সার্ভারের LAN IP বা HTTPS domain বসাতে হবে।

## প্রথম লগইন

- প্রথমবার অ্যাপ চালু হলে Admin account তৈরির ফরম আসবে।
- Username কমপক্ষে ৪ অক্ষর এবং password কমপক্ষে ৮ অক্ষর দিন।
- এরপর Admin dashboard থেকে Teacher/Student login account তৈরি করুন।
- Student account তৈরি করার সময় সংশ্লিষ্ট শিক্ষার্থী রেকর্ড নির্বাচন করুন।
- Teacher/Student account-এর প্রাথমিক পাসওয়ার্ড নিরাপদভাবে সংশ্লিষ্ট ব্যক্তিকে দিন; পরে password change/reset feature যোগ করা উচিত।

## ডিফল্ট গ্রেডিং স্কেল

| নম্বর | Grade | Grade Point |
|---:|:---:|---:|
| ৮০–১০০ | A+ | 5.00 |
| ৭০–৭৯ | A | 4.00 |
| ৬০–৬৯ | A- | 3.50 |
| ৫০–৫৯ | B | 3.00 |
| ৪০–৪৯ | C | 2.00 |
| ৩৩–৩৯ | D | 1.00 |
| ০–৩২ | F | 0.00 |

বর্তমান GPA হলো সংরক্ষিত বিষয়গুলোর grade point-এর সাধারণ গড়; কোনো বিষয়ে F থাকলে GPA 0। Optional subject-এর অতিরিক্ত GP, বিষয়ভিত্তিক ভিন্ন পূর্ণমান/পাস নম্বর, ব্যবহারিকের শর্ত, এবং ২০২৬ সালের NCTB/বোর্ড-নির্ধারিত বিশেষ নিয়ম এখনো চূড়ান্তভাবে কনফিগার করা হয়নি। বিদ্যালয়ের অনুমোদিত grading policy যাচাই করে ব্যবহার করার আগে সেট করতে হবে।

## গুরুত্বপূর্ণ সীমাবদ্ধতা — Production ব্যবহারের আগে আবশ্যক

এটি একটি **কার্যকরী source-code starter/prototype**, এখনো নিরাপত্তা-পরীক্ষিত বা বিদ্যালয়ে সরাসরি চালু করার মতো certified production release নয়।

1. বর্তমানে API sync endpoint কেবল শিক্ষার্থী তথ্যের জন্য; শিক্ষক, হাজিরা, নম্বর, ফি ও user account-এর cloud sync এখনো সম্পূর্ণ নয়।
2. বহু ডিভাইসে একই তথ্য সম্পাদনার conflict resolution, offline queue retry, server authentication এবং encrypted backup যোগ করতে হবে।
3. বর্তমান local login একটি প্রাথমিক salted hash ব্যবহার করে; production-এ শক্তিশালী password hashing (যেমন Argon2id/bcrypt), rate limit, session expiry, password reset এবং server-side role enforcement আবশ্যক।
4. Admin/Teacher/Student menu আলাদা করা হয়েছে, কিন্তু API/data-layer permission enforcement ও পূর্ণ audit log এখনো যোগ হয়নি।
5. ফি অংশে payment entry ও total collection আছে; বকেয়া নির্ধারণ, refund, দৈনিক cashbook, আয়-ব্যয়, ব্যাংক reconciliation ও পূর্ণাঙ্গ receipt print এখনো বাকি।
6. PDF/Excel output এবং Android/Windows build বাস্তব ডিভাইসে পরীক্ষা করতে হবে। এই পরিবেশে Flutter SDK না থাকায় build/test run করা হয়নি।
7. ৮০ জনের তালিকা export করা যায়; ৮০ জনের বেশি থাকলেও তালিকা স্বয়ংক্রিয়ভাবে সীমাবদ্ধ করা হয়নি।
8. শিক্ষার্থীর জন্মনিবন্ধন, ঠিকানা, অভিভাবকের তথ্য ইত্যাদি ব্যক্তিগত ডেটা; বাস্তব ডেটা দেওয়ার আগে access control, encryption, backup policy ও অনুমোদন নিশ্চিত করুন।

## পরবর্তী production checklist

- বিদ্যালয় কর্তৃপক্ষের অনুমোদিত বিষয় তালিকা, পূর্ণমান, CQ/MCQ/প্র্যাকটিক্যাল বিভাজন, পাস নম্বর ও GPA policy সেট করা
- server database (PostgreSQL/MySQL), HTTPS, authentication ও role permission
- সকল মডিউলের দুই-মুখী sync ও conflict handling
- password reset, user disable, audit trail
- backup/restore ও data export
- Android APK এবং Windows installer build
- শিক্ষক/অফিস সহকারী/প্রধান শিক্ষক দিয়ে UAT ও ফলাফল যাচাই
