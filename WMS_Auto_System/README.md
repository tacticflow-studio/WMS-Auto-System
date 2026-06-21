# Python WMS Automation System - Google Sheets Integration (PoC)



This repository contains a lightweight, backend Python script designed to automate warehouse management system (WMS) tasks by syncing inventory data directly with Google Sheets API. 



> ⚠️ **PROJECT STATUS: ARCHIVED / AS-IS**  

> This project was an internal Proof of Concept (PoC). It is now **fully functional but archived and no longer maintained**. No bug fixes, updates, or technical support will be provided. Feel free to fork and adapt the code for your own snippets!



---



## 🔥 Features Built Inside

- **Automated Tallying & Sync:** Designed to stream inventory counts into structured Google Sheets.

- **Service Account Integration:** Secure backend authentication using Google Cloud service account JSON keys.

- **Lightweight Execution:** Optimized to run seamlessly via a simple batch startup script (`fire.bat`).



## 🛠️ How to Use (For Geeks)

1. Clone the repository.

2. Create your Google Cloud Service Account, download the JSON key, and name it `service_key.json`.

3. Share your target Google Sheet with your Service Account email, granting "Editor" permissions.

4. Update `config.json` with your Google Sheet URL.

5. Double-click `fire.bat` to launch the script.



---



## 🚀 LOOKING FOR A READY-TO-USE COMMERCIAL SOLUTION?



While this Python backend served its purpose as an internal tool, it requires environment configuration and isn't built for non-technical retail or warehouse staff.



If you are looking for a **plug-and-play, gorgeous frontend interface** to run your retail shop or inventory flow without touching a single line of terminal code, check out my flagship commercial product:



### 🛍️ [TacticFlow Studio - POS Web Template] (https://tacticflow.lemonsqueezy.com/checkout/buy/54c22495-a676-4624-967f-c914006564a5)



**Why choose TacticFlow POS?**

- **Zero Setup Hassle:** Beautiful, responsive UI built for modern web browsers.

- **Ready for Production:** Designed with modern web standards to handle live daily transactions seamlessly.

- **Instant Deployment:** Download, customize, and launch your business dashboard in minutes.



👉 **[Get Instant Access to TacticFlow POS Now!](YOUR_LEMON_SQUEEZY_LINK_HERE)**



