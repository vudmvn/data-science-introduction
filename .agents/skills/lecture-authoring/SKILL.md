---
name: lecture-authoring
description: >-
  Authoring, updating, and verifying the NEU Data Science (FDA.6.1.2.01.V)
  course materials: 8-file HTML/Markdown lecture, quiz, and auto-graded practice
  bundles under lectures/lecture-<N>/, unified PNG certificates across all three
  material types, and the 10-week portal index in index.html and README.md.
  Use whenever creating a new lecture module from a PDF slide deck, syncing
  a lecture Markdown file with its interactive HTML counterpart, updating PNG
  certificates, or updating the course week index.
---

# Lecture Authoring & Verification Guide (`FDA.6.1.2.01.V`)

Use this skill when building or updating lecture modules (`lecture-1`..`lecture-9`), syncing `.html` and `.md` pairs, maintaining unified PNG certificates, or updating `index.html` and `README.md`.

## 1. Per-Lecture 8-File Bundle (`lectures/lecture-<N>/`)

Every complete lecture module contains 8 deliverables derived strictly from its source slide PDF (`Bài <N>_*.pdf`):

| Type | Interactive Web | Student `.md` (No Answers) | Complete / Key `.md` |
| :--- | :--- | :--- | :--- |
| **Bài giảng (Lý thuyết)** | `bai-<N>-bai-giang-tuong-tac.html` | — | `bai-<N>-bai-giang-tuong-tac.md` |
| **Quiz trắc nghiệm (30 câu · 100đ)** | `bai-<N>-quiz-tu-cham.html` | `bai-<N>-quiz-tu-cham.md` | `bai-<N>-quiz-dap-an.md` |
| **Bài tập tự làm (10 bài · 100đ)** | `bai-<N>-bai-tap-tu-lam.html` | `bai-<N>-bai-tap-tu-lam.md` | `bai-<N>-bai-tap-dap-an.md` |

Use the recurring business case (**NeuTech Coffee**) and economic/business examples aligned with NEU student profiles.

---

## 2. Interactive Lecture Rules (`bai-<N>-bai-giang-tuong-tac.html`)

1. **Sequential Structure & Gating:**
   - Organize into 10 sequential sections (`#lesson0`..`#lesson9`), each mapping to explicit PDF page numbers (`PDF tr. ...`).
   - End each lesson with a 1-question checkpoint (`.gate-box`) unlocking the next lesson; end the module with an 8-question final quiz (`#finalLesson`) requiring **>= 7/8** to unlock the certificate.
   - Persist shared student profile under `ds_course_student_profile_v1` and lesson progress under `ds<N>_lesson_progress_<studentId>`.
2. **Rich Pedagogical UI Components:**
   - Combine clear conceptual prose with `.visual-pipeline`, `.visual-flow`, `.visual-hierarchy`, `.visual-memory`, `.visual-risk`, `.concept-box`, `.business-box`, `.pitfall-box`, `.theory-tip`, and `.responsive-table`.
   - Never quote unverified hero stats: update hero chips/metrics to match the exact rendered counts of lessons, example playgrounds (`.py-playground` without `.practice`), and practice playgrounds (`.py-playground.practice`).
3. **Interactive Code Runner:**
   - Pure-Python modules (`lecture-2`, `lecture-3`) may use `MiniPython`; modules requiring third-party data libraries (`pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`) must run via a **Pyodide WebWorker** (`https://cdn.jsdelivr.net/pyodide/v0.27.7/full/`) loading the exact packages needed.
   - Every `.py-playground.practice` block must include a `<details class="hint">` sample solution right beneath it.

---

## 3. Full-Parity Markdown Lecture Rules (`bai-<N>-bai-giang-tuong-tac.md`)

**Critical Rule:** Never create an abridged summary `.md`! `bai-<N>-bai-giang-tuong-tac.md` must contain the full equivalent of `bai-<N>-bai-giang-tuong-tac.html`:

1. **Header & Roadmap Overview Table:** List links to `.html`, source PDF, quiz `.md`, practice `.md`, and an overview table with exact PDF page references and exact per-lesson code block counts (`X ví dụ + Y thực hành`).
2. **Complete Section Content (`MỤC 01/10`..`10/10`):**
   - Preserve all theory paragraphs, Markdown tables (escape literal `|` inside cells as `\|`), and callout blockquotes (`> 💡`, `> 💼`, `> ⚠️`, `> 📌`).
   - Convert HTML visual blocks (`.visual-flow`, `.visual-hierarchy`, `.visual-memory`, `.visual-risk`, `.visual-pipeline`) into structured numbered/bulleted Markdown lists or comparison bullets.
3. **Code Blocks + Live Outputs + Practice Solutions:**
   - Include all non-practice example code blocks **plus their verified `Kết quả in ra (Output):` `text` fenced block** obtained from running the snippet with the real Python/library runtime.
   - Include all `.practice` fill-in-the-blank starter blocks **followed immediately by `> 💡 **Xem lời giải mẫu Thực hành XX:**`** and its Python solution block.
4. **Checkpoints, Final Quiz & Full Answer Keys:**
   - Render each section's Checkpoint cleanly (`- [ ] **A.** ...`, avoiding duplicated `"A. A."` prefixes or trailing UI button text).
   - Render all 8 Final Quiz questions, the unified Certificate text format (`B<N>-[Năm]-[MãHexNgẫuNhiên]`), and 3 Answer Key sections at the end: (1) 10 Checkpoints table, (2) consolidated solutions for all `.practice` blocks, (3) 8 Final Quiz answers table.

---

## 4. Quiz & Practice Pack Conventions

1. **30-Question Quiz (`bai-<N>-quiz-tu-cham.*`):**
   - Exactly **30 questions totaling 100 points**: 10 easy (`2đ`) + 10 medium (`3đ`) + 10 application/hard (`5đ`), balanced across 6–7 topics (`ALL_TOPICS`).
   - Validate programmatically that `BANK.length === 30`, `sum(q.points) === 100`, and `0 <= q.answer < q.options.length` for every item.
   - Generate `bai-<N>-quiz-tu-cham.md` (unanswered practice sheet) and `bai-<N>-quiz-dap-an.md` (with answer key & explanations).
2. **10-Exercise Auto-Graded Practice (`bai-<N>-bai-tap-tu-lam.*`):**
   - Exactly **10 tasks (`p01`..`p10`) x 10đ = 100 points**, each graded by **3 real unit testcases** (`items`).
   - Ensure browser Python runner converts non-JSON objects safely (`_safe` handling `Series`, `Index`, `DataFrame`, `NaN`, `numpy` scalars/arrays when using Pandas/NumPy).
   - Verify all `10 x 3 = 30` testcases against local Python before finishing.

---

## 5. Unified PNG Certificate Formats (All Lectures)

Keep visual layout, dimensions, headers, cards, and filename conventions identical across all lectures:

1. **Lý thuyết (`bai-<N>-bai-giang-tuong-tac.html`):**
   - Canvas `1600x1000`, top gradient strip, gold/slate multi-frame border with corner L-ornaments, header `HỌC LIỆU TƯƠNG TÁC  •  BÀI <NN>`, title `CHỨNG NHẬN / HOÀN THÀNH BÀI HỌC`, student info + completion summary (`10 / 10 mục hoàn thành • ...`), ID `B<N>-YYYY-<HEX>`, circular serrated seal (`KHDL / HOÀN THÀNH`).
   - Download filename: `chung_nhan_hoan_thanh_bai_<N>_<studentId>.png`.
2. **Quiz (`bai-<N>-quiz-tu-cham.html`):**
   - Dark navy header `PHIẾU ĐIỂM TỔNG KẾT · QUIZ BÀI <N>`, student info panel, 4 tinted summary KPI cards (`Tổng điểm X/100`, `Câu đúng X/30`, `Đã trả lời`, `Nhóm đã chấm`), topic progress bars (`ĐIỂM THEO CHỦ ĐỀ`), and 2-column per-question score grid (`ĐIỂM CHI TIẾT THEO CÂU`).
   - Download filename: `phieu_diem_quiz_bai_<N><suffix>.png`.
3. **Bài tập (`bai-<N>-bai-tap-tu-lam.html`):**
   - Dark navy header `PHIẾU ĐIỂM TỔNG KẾT · BÀI TẬP BÀI <N>`, student info panel, 4 tinted summary KPI cards (`Tổng điểm X/100`, `Đã chấm X/10 bài`, `Đạt tối đa`, `Trạng thái`), and 10-row task table (`ĐIỂM CHI TIẾT THEO BÀI TẬP`).
   - Download filename: `phieu_diem_bai_tap_bai_<N><suffix>.png`.

---

## 6. Portal Index & Structure (`index.html`, `README.md`)

1. Keep the 10-week roadmap aligned **1-to-1** with the recurring course schedule:
   - Weeks 1–9 map directly to `Bài 1`..`Bài 9` (`Bài 4` = Pandas + **Kiểm tra 1**; `Bài 5` = Nhập/lưu trữ dữ liệu; `Bài 6` = Làm sạch/chuẩn bị; `Bài 7` = Sắp xếp/biến đổi; `Bài 8` = Trực quan hoá + **Kiểm tra 2**; `Bài 9` = Các mô hình học máy có giám sát).
   - Week 10 = `Bài luyện tập tổng hợp không tính điểm (Trắc nghiệm)` & ôn tập.
2. **No Cohort-Specific Dates:** Never hardcode semester-specific opening/closing timestamps (keep descriptions reusable for every cohort).
3. Update `#filterPills` counts in `index.html` to match `weeksData` exactly, set `hasMaterials: true` and `materials` links once a lecture's HTML files exist, and document all new files in `README.md`.

---

## 7. Verification Checklist Before Reporting Done

1. Run a Python verification script against local `python` / `pandas` checking:
   - All 10 practice tasks x 3 testcases pass (`30/30` assertions).
   - All non-practice code examples inside `bai-<N>-bai-giang-tuong-tac.html` execute with 0 errors and match the outputs written in `bai-<N>-bai-giang-tuong-tac.md`.
2. Run Chrome headless CDP (`chrome.exe --headless=new --disable-gpu --remote-debugging-port=...`) against `index.html`, `bai-<N>-bai-giang-tuong-tac.html`, `bai-<N>-quiz-tu-cham.html`, and `bai-<N>-bai-tap-tu-lam.html`:
   - Confirm 0 uncaught JS/runtime errors (`window.alert` stubbed so it never blocks CDP).
   - Trigger and save all 3 PNG certificates and inspect them visually to confirm layout, Vietnamese typography, seals, and zero text overlap.
   - Verify all material links in `index.html` point to existing files on disk.
