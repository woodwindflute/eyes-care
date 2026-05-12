# 👁 眼睛保養助手 — Eyes Care Acupoint Coach

> 給工程師（或任何長時間用眼者）的中醫穴位按摩日程助手。  
> A single-file HTML app that guides Traditional Chinese Medicine acupoint massage on a daily schedule, with voice cues designed for eyes-closed practice.

純前端、單檔 HTML、用瀏覽器打開就能跑，無需任何安裝。  
Pure front-end, zero dependencies, zero build step — just open the HTML file.

🔗 **線上版 / Live Demo**：<https://woodwindflute.github.io/eyes-care/>

---

## ✨ 特色 Features

- 🕐 **6 段日程提醒** — 07:30 / 10:30 / 12:30 / 15:30 / 18:00 / 22:30，到時間自動跳系統通知 + 引導視窗  
  *6 scheduled sessions per day with system notifications.*
- 🗣 **中文語音引導** — 閉著眼也跟得上節奏（準備 → 三、二、一 → 按下 / 畫圈）  
  *Mandarin (zh-TW) voice guidance — designed for eyes-closed practice.*
- 🎯 **8 個穴位 × 兩種手法** — 眼周用「揉圈 10 秒 / 休 2 秒」，其他用「按 5 秒 / 放 2 秒」  
  *8 acupoints, two techniques (gentle circle for eye-zone, press-and-release for others).*
- 🎨 **依功效配色** — 紅藍綠紫橘，一眼看出每個穴位是處理什麼  
  *Color-coded by therapeutic effect.*
- 👀 **視覺定位** — 每個穴位顯示頭部圖 + 閃動圓點精確標出位置  
  *Each acupoint shows a head diagram with a pulsing dot marker.*
- 🔧 **點圖即調** — 內建座標校準工具，圓點位置可自訂（存 localStorage）  
  *Built-in click-to-calibrate tool for fine-tuning marker positions.*
- 🚀 **單檔可離線** — 頭部圖以 base64 內嵌，丟到任何地方都能跑  
  *Single self-contained file (image embedded as base64) — works fully offline.*

---

## 🚀 開始使用 Quick Start

1. 下載 `index.html`  
2. 用瀏覽器打開（建議 Chrome / Edge / Safari）  
3. 點 **🔔 開啟通知** 授權系統通知  
4. **釘選分頁**（pin tab）或在瀏覽器「安裝為應用程式」讓它常駐  
5. 等通知，或隨時點擊任一排程 / 急救組合手動開始

```bash
# 或從 GitHub clone
git clone https://github.com/woodwindflute/eyes-care.git
cd eyes-care
start index.html      # Windows
open  index.html      # macOS
xdg-open index.html   # Linux
```

> 💡 分頁需保持開啟才能準時跳通知，這是瀏覽器限制。  
> *The tab must stay open for scheduled notifications to fire — a browser limitation.*

---

## 📅 日程設計 Daily Schedule

| 時段 | 情境 | 穴位組合 |
| --- | --- | --- |
| **07:30** | 起床醒眼 + 消眼袋 | 睛明・四白・瞳子髎 |
| **10:30** | 上午工作中段（防疲勞） | 攢竹・魚腰 |
| **12:30** | 午休完整套（含全身氣血） | **全部 7 穴 + 合谷** |
| **15:30** | 下午高壓時段（卸頭壓） | 太陽・絲竹空・合谷 |
| **18:00** | 下班收尾 | 瞳子髎・攢竹・太陽 |
| **22:30** | 睡前放鬆 + 美容 | 四白・攢竹・魚腰 |

另有 4 組**急救組合**：眼睛痠 / 頭痛 / 提神 / 焦慮，隨時一鍵啟動。  
Plus 4 quick-relief combos for sudden eye strain, headache, drowsiness, or pre-meeting anxiety.

---

## 🎨 穴位顏色對照 Acupoint Color Code

| 顏色 | 功效 | 穴位 |
| --- | --- | --- |
| 🔴 紅 Red | 改善血液循環 / 眼壓 | 睛明、瞳子髎 |
| 🔵 藍 Blue | 舒緩疲勞 / 釋放壓力 | 攢竹、絲竹空、太陽 |
| 🟢 綠 Green | 放鬆眉骨肌肉 | 魚腰 |
| 🟣 紫 Purple | 美容 / 眼下循環（眼袋、黑眼圈） | 四白 |
| 🟠 橘 Orange | 全身氣血（手部虎口穴） | 合谷 |

---

## 🔉 引導機制 Audio Guidance

每個穴位進入流程 / Each acupoint flow:

1. **準備 4 秒 Prep (4s)** — 語音「準備按壓 / 準備畫圈 + 穴位名」→ 倒數念「三、二、一」
2. **循環階段 Cycle phases**  
   - 按壓型 Press: 「按下」5 秒 → 「放開」2 秒 → 循環  
   - 揉圈型 Circle (眼周): 「畫圈」10 秒 → 「休息」2 秒 → 循環
3. **完成 Done** — 清脆鐘聲提示，自動進到下一穴

語音可一鍵切換（🔊 ↔ 🔇），偏好存於 localStorage。  
Voice toggle is available; preference persists in localStorage.

---

## ⚠ 按壓要點 Tips

- 力道以**酸脹**為準，不是痛 / Aim for *sour-distending* sensation, not pain
- **眼周**（睛明、四白、瞳子髎）要輕，避免壓到眼球 / Eye-zone points: be gentle
- 配合**深呼吸**（吸 4 秒 / 吐 6 秒）效果更好 / Pair with deep breathing
- 此工具**僅供保健參考**，非醫療診斷；眼疾患者請先諮詢醫師 / **Not medical advice** — consult a clinician for any eye condition

---

## 📁 檔案說明 Files

| 檔案 | 用途 |
| --- | --- |
| `index.html` | 主程式，所有 HTML / CSS / JS 與圖片都在這一個檔案 |
| `682661.jpg` | 原始頭部穴位圖（教學素材） |
| `682665.jpg` | 依功效著色後的版本（給 README 用） |
| `mark_points.py` | 把原圖文字依顏色重新著色的 Python 腳本（Pillow） |

---

## 🛠 技術 Tech

- Vanilla HTML / CSS / JS — 無框架、無 build  
- `Notification API` — 排程系統通知  
- `Web Audio API` — 提示音 / 鐘聲  
- `SpeechSynthesis API` — 中文 zh-TW 語音引導  
- `localStorage` — 已完成記錄、座標校準、語音偏好  
- Image embedded as **base64 data URI** — 完全離線、單檔分享

---

## 🙏 致謝 Credits

- 穴位介紹內容感謝 Threads `@titndoctor99` 的護眼知識分享
- 中醫穴位屬於公共傳統知識（Traditional Chinese Medicine, public domain）  
- 頭部穴位圖為通用教學素材

---

## 📄 License

MIT — 隨意使用、修改、分享。  
*MIT licensed — use, modify, share freely.*

本工具僅供日常保健參考，**不構成醫療建議**。  
*This tool is for general wellness reference only and does **not** constitute medical advice.*
