# paper-figures-share: điểm mạnh cần giữ và kế hoạch phát triển

Tài liệu này gồm bốn phần: (A) những gì skill đang làm tốt và không được làm hỏng, (B) những chỗ còn yếu, (C) kế hoạch: tính năng mới, thứ cần học từ bộ dữ liệu figure, và luồng tương tác với user, (D) bộ dữ liệu figure đã có và những gì nó cho thấy.

Bản này đã được đối chiếu với code của skill (`paper-figures/` (trước đây `paper-figures-share/`)), với trang hướng dẫn hình của Nature và IEEE (đọc ngày 17/12/2026), và với bộ dữ liệu đã cào. Mục E liệt kê những gì đã làm trong skill; mục F liệt kê các thay đổi so với bản roadmap trước.

Nguyên tắc xuyên suốt: **gu của user đi trước, sự thật của paper không thương lượng, bản quyền ảnh mặc định an toàn, không giao bản chưa tự soát.**

---

## A. Điểm mạnh hiện tại, phải giữ

Mỗi mục kèm cách bảo vệ, để tính năng mới không làm mất nó.

| # | Điểm mạnh | Hiện làm bằng gì | Cách bảo vệ khi mở rộng |
| --- | --- | --- | --- |
| 1 | **Vẽ khớp với paper.** Lập bảng ký hiệu trước khi vẽ; mỗi ký hiệu, tên module, con số, đơn vị đều có nguồn (mục, phương trình, trang, hoặc file và dòng code) | `SKILL.md` mục 2, `notation-and-sources.md` | Mọi nhánh mới, kể cả "sáng tạo tự do", vẫn bắt buộc có bảng ký hiệu. Không có bảng thì không vẽ |
| 2 | **Thống nhất annotation.** Một ký hiệu một nghĩa trong cả hình và giữa các hình của một bài; cùng một phương pháp cùng một màu ở mọi hình | bảng ký hiệu + một theme dùng chung cho sơ đồ và chart | Thêm bước "rà ký hiệu toàn bài" (mục C3.7) thay vì nới lỏng |
| 3 | **Đọc codebase khi paper không nói rõ**, báo mọi chỗ code và paper lệch nhau, không đoán số | `SKILL.md` mục 2 | Giữ nguyên câu "never guess a number" |
| 4 | **Hỏi trước khi vẽ.** Gu thuộc về user: xin reference, màu, thứ không thích, venue, bề rộng; dựng theme từ đó và cho xem trước | `intake-ask-first.md`, `style_profile.py`, `palette_from_image.py`, `theme_gallery.py` | Luồng mới (mục C2) mở rộng cổng này, không thay thế |
| 5 | **File sửa được.** Sơ đồ là shape gốc trong `.pptx` và `.drawio`, kèm PDF vector; chart là script đọc file kết quả thật | `figkit.py`, `build.py` | Mọi layout mới phải xuất được cả ba định dạng |
| 6 | **Tự kiểm tra.** Cỡ chữ khi in, chữ tràn ô, nhãn chồng nhau, đường cắt qua nhãn, đầu mũi tên bị che, mũi tên xiên, hình quá dày | `lint_figure.py`, `check_drawio.py` | Mọi option sinh tự động phải qua lint trước khi đưa user xem. Thêm hình thử cho lint (mục C5, giai đoạn 1) để lỗi đo sai không lặp lại |
| 7 | **Trung thực.** Không bịa số liệu, không chọn ví dụ cho đẹp, không chép figure của bài khác, nói rõ cái gì chưa kiểm | các file nhánh, phần "Not verified" khi giao | Giữ nguyên; áp dụng luôn cho ảnh lấy từ ngoài (mục C4) |
| 8 | **Năm nhánh chi tiết**: method, introduction/teaser, motivation, qualitative, data visualization | `branch-*.md` | Thư viện style mới gắn vào từng nhánh, không gộp nhánh |
| 9 | **Kỷ luật sơ đồ**: màu theo vai trò, tối đa hai điểm nhấn, phép thử xóa bớt, ngân sách độ phức tạp | `diagram-discipline.md` | Bài học "màu lung tung" ở Figure 19.1 đưa vào làm ví dụ |
| 10 | **Hiểu bài y khoa**: sơ đồ bệnh nhân, chia tập theo bệnh nhân, chuẩn tham chiếu, ẩn danh ảnh, bảng màu trầm | `medical-figures.md`, `clinical-ai-figure-patterns.md` | Giữ phần "10 bài đọc tay" (có số đo cỡ chữ từ PDF vector mà bộ dữ liệu ảnh không có); **bổ sung**, không thay, bằng thống kê từ bộ dữ liệu mới (mục D). Sửa câu "chưa từng chạy khảo sát" trong `medical-figures.md` |
| 11 | **Xin nguồn và tự soát** (đã có một phần): hỏi xin codebase khi paper thiếu; có checklist đối chiếu hình với paper | `SKILL.md` mục 2 và 4, `method-consistency-checklist.md` | Nâng thành hai bước chính thức của luồng: bước 2 (nguồn nội dung) và bước 9 (tự review 2–3 vòng) |

---

## B. Chỗ còn yếu (rút từ lần làm Figure 19.1 và từ lần đối chiếu code)

1. **Layout chưa đa dạng.** Năm layout vừa làm là năm cách xếp cùng một bộ khối. Skill chưa có thư viện bố cục học từ figure thật.
2. **Hiểu biết về style còn mỏng.** Phần y khoa dựa trên hướng dẫn tạp chí và 10 bài đọc tay, chưa có thống kê. (Bộ dữ liệu ở mục D lấp phần lớn chỗ này.)
3. **Mỗi figure vẫn là một script viết tay với tọa độ tuyệt đối.** Sinh 3–5 option mỗi vòng vẫn tốn công và dễ lỗi.
4. **Cổng "hỏi trước" là chỉ dẫn, chưa phải cơ chế.** `build.py` không đọc `figure_profile.json`; trong phiên vừa rồi chính mình đã vẽ trước khi hỏi đủ.
5. **Chưa có vòng tự review bắt buộc.** Bản màu "lung tung" và các nhãn chồng nhau ở Figure 19.1 đã tới tay user trước khi được soát.
6. **Có luật về ảnh nhưng chưa có cơ chế.** `SKILL.md` đã yêu cầu ghi nguồn và giấy phép ảnh, checklist mục 12 cũng vậy, nhưng không có bảng nguồn, không có bước hỏi, nên ảnh airway và ảnh LAD vẫn được dùng mà chưa kiểm.
7. **Chuẩn venue chưa thành dữ liệu.** Quy định Nature nằm rải trong `medical-figures.md`; **IEEE chưa có ở đâu trong skill**. Xung đột "chữ to" với trần 7 pt của Nature phải xử lý tay. Lint mặc định tối thiểu 6 pt cho mọi venue.
8. **Không tự vẽ được minh họa** (giải phẫu, thiết bị); chỉ có khối, đường và ảnh chèn.
9. **Lint đo chữ sai.** Hình vẽ bằng Arial nhưng lint đo bằng Times (Arial rộng hơn khoảng 10%, nên lint bỏ sót chữ tràn ô). Trên macOS lint còn không tìm thấy file font nào, nên mọi nhãn chỉ được ước lượng 0,5 em mỗi ký tự. **Đã sửa ngày 17/12/2026** (mục E).
10. **Hai skill chồng nhau.** `paper-method-figure` và `paper-figures-share` cùng nhận yêu cầu "vẽ method figure". Khi cả hai cùng được cài, không biết skill nào sẽ chạy.
11. **Chưa thử với người dùng mới** và chưa thử trên Windows.

---

## C. Kế hoạch

### C1. Dùng bộ dữ liệu figure đã cào như thế nào

Bộ dữ liệu được phân loại theo bốn chiều (loại figure, style thiết kế, layout, màu sắc), mỗi chiều là một cây nhóm. Skill sẽ dùng nó làm **thư viện tham chiếu**, không phải kho ảnh để chép.

**Schema, khớp với cách bộ dữ liệu đã được phân loại** (`figure_library/labels.csv`, `figure_library_charts/labels.csv`; mỗi dòng một hình):

| Trường | Có sẵn chưa | Ví dụ | Dùng để |
| --- | --- | --- | --- |
| `fid`, `pmcid`, `source` (link bài), `journal`, `tier`, `year`, `label` (Fig. 2, Extended Data Fig. 3) | có | `F0007`, `Nat Med`, `nature-flagship` | truy nguồn, lọc theo venue |
| `licence` | có ở `metadata.csv`, **cần chép sang `labels.csv`** | `CC BY 4.0` | ghi công; mọi hình hiện có đều là CC BY (mục D) |
| `quality` (1–5), `keep`, `drop_reasons`, `lesson` | có | `4`, `true`, `[]`, "một màu nhấn cho mô hình đề xuất" | chỉ học từ nhóm được giữ; `drop_reasons` cho ví dụ "đừng làm" |
| `type`, `type_secondary` | có | `M.overview`, `D.performance` | khớp với nhánh của skill |
| `design` | có | `flat.card`, `illus.scientific`, `tech.tensor`, `hybrid` | gợi ý style preset |
| `layout`, `layout_secondary` | có | `flow.chevron`, `comp.panels_abc`, `branch.parallel_merge` | chọn mẫu bố cục |
| `colour`, `temperature`, `palette_note`, `palette` (hex đo từ ảnh), `n_colours`, `saturation`, `bg` | có | `neutral.accent`, `cool` | dựng theme |
| `chart_kinds`, `chart_style` | có cho 542 chart | `curve.roc`, `enc.highlight_one`, `annot.direct_labels` | nhánh chart (C3.12) |
| `caption` | có ở `index.csv` | | hiểu hình nói gì; phát hiện hình chép lại từ nguồn khác |
| `aspect`, `n_panels` | **chưa có**, đo được từ ảnh | | luật mặc định cho tỉ lệ khung và số panel |
| `n_blocks`, `n_arrows`, `text_pt_median`, `font_family` | **không đo được từ ảnh raster.** Chỉ đo được từ PDF vector của 17 bài full-text đã tải, hoặc bằng cách đếm tay một mẫu nhỏ | | ngân sách độ phức tạp, cỡ chữ theo venue |

Mã các nhóm có dạng `nhóm.nhóm_con`, định nghĩa trong `figure_library/review/TAXONOMY.md`. Các nhóm như `lanes`, `hub-spoke`, `nested-timeline` ở bản trước không có trong taxonomy: muốn dùng thì phải thêm vào taxonomy và gán lại, không đặt tên riêng trong skill.

**Thứ học được, theo từng chiều:**

- **Loại figure** → mỗi loại thường gồm panel gì, đặt ở vị trí nào trong bài, bao nhiêu khối. Kết quả: bảng "loại hình → mẫu bố cục hay dùng" cho từng nhánh.
- **Layout** → một bộ **mẫu bố cục tham số hóa** (mục C3.2): mỗi nhóm layout trong cây thành một hàm dựng, có số cột, số làn, hướng đọc, vị trí chú giải.
- **Style thiết kế** → một bộ **style preset** độc lập với màu: khối tô hay viền, bo góc, độ dày nét, kiểu mũi tên, có dải tiêu đề hay không, mật độ.
- **Màu** → bảng màu theo vai trò cho từng nhóm, kèm tần suất theo venue. Kết quả: theme mới, và thay các theme "lấy cảm hứng" hiện tại bằng theme có số đo.

**Luật khi học:**

- Học **đặc trưng** (số đo, mẫu, bảng màu), không lưu bố cục cụ thể của một hình để tái tạo.
- Mỗi luật rút ra phải ghi dựa trên bao nhiêu hình, venue nào, năm nào.
- Chỉ nhúng thumbnail vào skill khi giấy phép cho phép; còn lại lưu mô tả và link.
- Tách thống kê theo venue: Nature-family và IEEE là hai nhóm ưu tiên. Nhưng phần IEEE trong bộ dữ liệu chủ yếu là các tạp chí open access (IEEE Access, J Transl Eng Health Med, Open J Eng Med Biol); chỉ 97 trong 503 hình IEEE (19%) là IEEE Transactions (mục D). Luật "theo IEEE" rút từ đây chủ yếu phản ánh IEEE open access; khi cần chuẩn của TMI hay TBME thì lọc riêng nhóm Transactions.
- Điểm chất lượng do các agent review gán, chưa có người chấm. Trước khi dùng `quality` để lọc, user chấm khoảng 50 hình chọn ngẫu nhiên; nếu mức đồng ý với nhãn của agent dưới khoảng 70% thì chỉnh lại rubric và gán lại.
- Bộ dữ liệu chỉ có bài AI y khoa, năm 2022–2026, phần lớn năm 2026. Luật rút ra ghi rõ phạm vi này; với lĩnh vực khác thì đề xuất, không áp đặt.

### C2. Luồng tương tác với user

Mục tiêu: ra kết quả đúng và ưng ý trong ít vòng nhất mà không đoán thay user. Mọi câu hỏi dùng nút chọn khi có công cụ hỏi.

**Giới hạn số lần hỏi.** Các bước 1–5 cộng lại là khoảng 20 câu hỏi (cổng hiện tại đã có 13). Hỏi lần lượt từng bước thì user mệt trước khi thấy hình nào. Vì vậy:

- **Lần hỏi 1** gộp bước 1–5 thành một tin nhắn, không quá 4 câu có nút chọn: loại figure, nguồn nội dung, gu (kèm 4–6 thẻ style), venue và ảnh. Mỗi câu có sẵn một lựa chọn "theo chuẩn venue / để mình đề xuất".
- **Lần hỏi 2** là bước 6 (chọn option). Các câu chi tiết như font, cỡ chữ, kiểu panel lấy mặc định theo venue rồi xác nhận một dòng trong kế hoạch ở bước 7, không hỏi riêng.
- Có `figure_profile.json` rồi thì lần hỏi 1 chỉ còn một dòng xác nhận.
- Không quá 2 lần hỏi trước khi user được xem bản nháp đầu tiên.

```
0. Nhận việc ─► 1. Loại figure ─► 2. Nguồn nội dung ─► 3. Gu ─► 4. Chuẩn venue ─► 5. Ảnh ─► 6. Options
   ─► 7. Chốt kế hoạch ─► 8. Dựng ─► 9. Tự review 2–3 vòng ─► 10. Giao và chỉnh theo user
```

**Bước 1. Loại figure.** Method, introduction/teaser, motivation, qualitative, chart, sơ đồ bệnh nhân, hay sửa hình có sẵn. Hỏi nếu chưa rõ.

**Bước 2. Nguồn nội dung. Xin càng nhiều càng tốt, nhưng không có thì vẫn làm.**

> "Để dựng cho chuẩn, bạn gửi giúp mình một trong các thứ sau, có gì gửi nấy: (1) paper hoặc tài liệu mô tả phương pháp, (2) nếu chưa có bài thì mô tả rõ phương pháp bằng lời, (3) codebase nếu được: repo, hoặc ít nhất file config, định nghĩa model và script train."

| User đưa gì | Skill làm gì | Mức tin cậy ghi trong bảng ký hiệu |
| --- | --- | --- |
| Paper + codebase | Lấy ký hiệu và tên gọi từ paper, lấy thông số (số layer, shape, thứ tự phép toán, phần nào train/freeze, loss) từ code; báo mọi chỗ hai bên lệch nhau | "đã đối chiếu paper và code", kèm file và dòng |
| Chỉ paper hoặc tài liệu | Vẽ theo paper; chỗ paper không nói rõ thì hỏi, không đoán | "theo paper, mục/phương trình/trang" |
| Chỉ mô tả bằng lời | Viết lại mô tả thành danh sách khối và bảng ký hiệu, gửi user xác nhận trước khi vẽ | "theo mô tả của user, đã xác nhận ngày ..." |
| Không có gì thêm | Vẫn dựng từ những gì có trong yêu cầu; phần nào chưa chắc thì đánh dấu "schematic" hoặc để trống, và liệt kê các giả định ở đầu kết quả | "giả định, chưa có nguồn" |

Hỏi xin codebase **một lần**, nêu lý do ngắn (để lấy đúng thông số), và không nài: user nói không có hoặc không tiện đưa thì thôi. Không bao giờ tự điền một con số không có nguồn.

**Bước 3. Gu của user. Luôn hỏi, luôn ưu tiên.**

> "Bạn đã có gu riêng cho hình này chưa? Nếu có, thả vào đây bất cứ thứ gì bạn thích: figure mẫu, ảnh, tên tạp chí hoặc bài báo, hoặc cả một thư mục/pool reference."

- **Có reference** → đọc màu và style từ đó, hỏi "bạn thích điểm gì ở từng cái: màu, bố cục, kiểu khối, mật độ, font?", dựng theme và style preset, cho xem trước.
- **Chưa có** → giới thiệu style tham khảo **theo đúng loại figure user đang cần**, lấy từ thư viện (C1): 4–6 thẻ, mỗi thẻ là một style kèm mô tả một dòng và ví dụ. User chọn hoặc trộn ("màu của A, bố cục của C").
- **"Tùy bạn"** → không tự chọn âm thầm; chuyển sang bước 6 với nhiều option hơn.
- Hỏi thêm thứ user **không thích**. Lưu tất cả vào `figure_profile.json`; lần sau chỉ xác nhận một dòng.

**Bước 4. Chuẩn venue.** Hỏi venue; nếu user chưa có, đề xuất Nature hoặc IEEE.

| | Nature-family | IEEE (journals/transactions) |
| --- | --- | --- |
| Bề rộng | 89 mm một cột, 183 mm hai cột | 3,5 in (88,9 mm) một cột, 7,16 in (182 mm) hai cột; tối đa 7,16 × 8,8 in |
| Font | Arial hoặc Helvetica | Danh sách khuyến nghị: Helvetica, Times New Roman, Arial, Cambria, Symbol |
| Cỡ chữ trong hình | 5–7 pt (tối thiểu 5, tối đa 7) | "khoảng 9–10 pt khi xem ở kích thước thật" |
| Nhãn panel | **a**, **b**: 8 pt, đậm, đứng, chữ thường | IEEE không quy định; (a), (b) là thói quen phổ biến. Hỏi user |
| Khác | tránh chữ màu (dùng chú giải thay), lưới nền, bóng đổ, icon thừa và chi tiết trang trí | thử đọc hình trên bản in xám; dùng cả màu và hình dạng để mang cùng một nghĩa; ảnh raster ≥ 300 dpi, line art ≥ 600 dpi |

Nguồn (đọc ngày 17/12/2026): Nature research figure guide, các trang "Preparing figures: our specifications" và "Building and exporting figure panels" (research-figure-guide.nature.com); IEEE Author Center, các trang "Create Graphics for Your Article", "File Formatting" và "Resolution and Size" (journals.ieeeauthorcenter.ieee.org). Từng tạp chí có thể khác; skill phải nhắc user kiểm trang hướng dẫn của đúng tạp chí.

Hai điểm cần sửa trong skill:

- `medical-figures.md` ghi Nature có khổ 1,5 cột (120 hoặc 136 mm). Trang hướng dẫn hiện tại không còn nêu khổ này; bỏ đi hoặc ghi rõ là lấy từ tài liệu cũ.
- Lint đang mặc định tối thiểu 6 pt. Với Nature dùng 5–7 pt (khuyên 6–7 pt); với IEEE dùng 9–10 pt. Hồ sơ venue (C3.4) phải truyền ngưỡng này vào lint.

Hỏi riêng bốn thứ, vì user hay muốn khác chuẩn: **theme màu, layout, cỡ chữ, font**. Khi lựa chọn của user vượt chuẩn venue (ví dụ chữ 9 pt cho Nature), làm theo user và báo một lần cái giá, kèm cách đưa về đúng chuẩn.

**Bước 5. Ảnh trong hình. Bắt buộc hỏi.** Chi tiết ở mục C4.

> "Hình này có cần ảnh thật không? (1) Dùng ảnh của chính bạn. (2) Mình tìm ảnh thật có giấy phép mở để đưa vào. (3) Không dùng ảnh, vẽ schematic. Nếu bạn không chọn, mình dùng schematic."

**Bước 6. Options: 3–5 phương án mỗi vòng.**

- Sinh bằng cách đổi **từng chiều** trong bốn chiều (layout, style, màu, mật độ/cỡ chữ), không đổi nội dung.
- Trình bày thành một bảng thumbnail có đánh số, mỗi option một dòng mô tả "khác gì, hợp khi nào, cái giá".
- Hai vòng: vòng 1 chọn layout (3–5 option, vẽ nhanh, một màu); vòng 2 chọn màu và style trên layout đã chọn (3–5 option). Tổng 3–10; hình đơn giản chỉ cần một vòng 3 option.
- User có thể trộn: "layout 2, màu của 4".
- Mọi option phải qua lint trước khi hiện.

**Chế độ sáng tạo.** Khi user muốn hình độc đáo, skill hỏi tiêu chí rồi tự do trong khung đó:

| Tiêu chí | Câu hỏi |
| --- | --- |
| Thông điệp | Người xem phải nhớ điều gì sau 5 giây? |
| Cảm giác | Tối giản, kỹ thuật, minh họa, ấm, lạnh? |
| Độ táo bạo | An toàn như tạp chí, hay khác hẳn số đông? |
| Thứ bắt buộc có | Khối, ảnh, công thức nào không được thiếu? |
| Thứ cấm | Màu, icon, kiểu khung nào không dùng? |
| Ràng buộc cứng | Venue, bề rộng, in đen trắng? |

Trong chế độ này skill được tự do về bố cục, ẩn dụ hình ảnh, nhịp điệu, nhưng **không** được tự do về ký hiệu, số liệu, thứ tự bước. Skill đưa 3 hướng khác hẳn nhau kèm lý do, không phải 3 biến thể màu.

**Bước 7. Chốt kế hoạch.** Một tin ngắn: loại hình, layout, theme, font và cỡ chữ, bề rộng, danh sách khối, nguồn ảnh, những gì bị bỏ. Kèm bảng ký hiệu và **danh sách tiêu chí của user** (mọi yêu cầu user đã nêu, đánh số, để bước 9 đối chiếu). Chờ user đồng ý.

**Bước 8. Dựng.** Như hiện tại, thêm bảng nguồn ảnh (C4).

**Bước 9. Tự review 2–3 vòng trước khi đưa user xem. Bắt buộc.**

Skill không giao bản dựng đầu tiên. Mỗi vòng nhìn hình bằng một con mắt khác, sửa, dựng lại, rồi mới sang vòng sau.

| Vòng | Câu hỏi | Kiểm cái gì | Công cụ |
| --- | --- | --- | --- |
| **1. Đúng chưa?** | Hình có nói sai điều gì không | Từng nhãn, ký hiệu, con số, đơn vị so với bảng ký hiệu; thứ tự khối so với paper và code; phần train/freeze; số liệu cộng khớp; mũi tên đúng chiều; không có nhãn mồ côi | bảng ký hiệu, `method-consistency-checklist.md`, đọc lại paper |
| **2. Đẹp và đọc được chưa?** | Người xem có đọc được ở cỡ in không | Lint sạch với ngưỡng cỡ chữ của venue (cỡ chữ, tràn ô, chồng nhãn, đường cắt chữ, mũi tên bị che); xem preview ở đúng bề rộng in và bản đen trắng; màu có đúng vai trò, có "lung tung" không; căn hàng, khoảng trắng, mật độ; phép thử xóa bớt; đúng chuẩn venue | `lint_figure.py`, preview, `figure_gray.png`, hồ sơ venue |
| **3. Đúng ý user chưa?** | Có đáp ứng từng tiêu chí user nêu không | Đối chiếu từng dòng trong danh sách tiêu chí ở bước 7 và trong `figure_profile.json`: theme, layout, font, cỡ chữ, thứ user không thích, nguồn ảnh, thông điệp chính | danh sách tiêu chí |

Luật của vòng review:

- **Tối thiểu hai vòng, tối đa ba.** Vòng 3 gộp được vào vòng 2 với hình đơn giản; hình cho bài nộp thì chạy đủ ba.
- **Lỗi ở vòng 1 phải sửa hết** trước khi sang vòng 2; không đánh đổi đúng lấy đẹp.
- Sửa ở vòng sau có thể làm hỏng vòng trước (đổi layout làm lệch nhãn), nên sau lần sửa cuối chạy lại lint và soát nhanh vòng 1.
- Với hình quan trọng, vòng 1 nên do một **agent khác chưa thấy quá trình dựng** thực hiện, chỉ được đưa hình, bảng ký hiệu và paper, để không tự chấm bài mình.
- Sau ba vòng mà còn vấn đề không tự giải quyết được (paper mâu thuẫn, tiêu chí của user xung đột với chuẩn venue, thiếu thông tin), **không giấu**: giao hình kèm danh sách vấn đề còn mở và câu hỏi cụ thể.
- Kết quả review giao kèm hình dưới dạng bảng ngắn: mỗi vòng tìm thấy gì, đã sửa gì, còn gì chưa kiểm được.

**Bước 10. Giao và chỉnh theo user.** Giao hình, script, bảng ký hiệu, bảng nguồn ảnh, bảng review. Mỗi lần chỉnh một thay đổi, nói rõ đã đổi gì, rồi chạy lại ít nhất vòng 2. Ghi lại mọi phản hồi về gu vào profile để lần sau không hỏi lại.

**Khi không có ai trả lời** (chạy tự động): dùng những gì user đã nói trước đó, chuẩn venue, theme mặc định, **schematic cho ảnh**; vẫn chạy đủ các vòng tự review; ghi ở đầu kết quả lựa chọn nào là mặc định và nội dung nào là giả định.

### C3. Tính năng và skill con cần thêm

| # | Tính năng | Mô tả | Phụ thuộc |
| --- | --- | --- | --- |
| 1 | **Thư viện style** | Chỉ mục từ bộ dữ liệu (C1): tra theo loại hình, venue, style, layout, màu; trả về thẻ tham khảo | dữ liệu đã phân loại |
| 2 | **Bộ mẫu bố cục tham số hóa** | Mỗi nhóm layout là một hàm: nhận danh sách khối và quan hệ, trả tọa độ. Thay tọa độ viết tay | cây layout |
| 3 | **Style preset tách khỏi màu** | Kiểu khối, nét, góc, mũi tên, dải tiêu đề, mật độ. Kết hợp tự do với theme màu | cây style |
| 4 | **Hồ sơ venue dạng dữ liệu** | `venues/nature.json`, `venues/ieee.json`: bề rộng, font, khoảng cỡ chữ, kiểu nhãn, luật màu, nguồn. Lint đọc file này và cảnh báo khi vượt | hướng dẫn tạp chí |
| 5 | **Bộ sinh option** | Từ một mô tả nội dung, sinh N hình theo các chiều đã chọn, chạy lint, ghép bảng thumbnail, xuất một pptx và một drawio nhiều trang | 2, 3, 4 |
| 6 | **Mô-đun ảnh và giấy phép** | Tìm ảnh, đọc giấy phép, lập bảng nguồn, sinh dòng ghi công, gắn nhãn placeholder | C4 |
| 7 | **Rà ký hiệu toàn bài** | Đọc paper, lập một bảng ký hiệu chung, đối chiếu mọi hình với text và với nhau, liệt kê chỗ lệch kèm trang | điểm mạnh 1–2 |
| 8 | **Chế độ sáng tạo** | Bảng tiêu chí + 3 hướng khác hẳn nhau | 2, 3 |
| 9 | **Cổng hỏi có kiểm tra** | `build.py` từ chối dựng bản chính thức khi `figure_profile.json` thiếu câu trả lời bắt buộc, trừ khi có cờ "unattended" | `style_profile.py` |
| 10 | **Bộ schematic dựng sẵn** | Hình khối đơn giản cho các đối tượng hay gặp (ảnh đầu vào, token, đường tín hiệu, cơ quan dạng sơ đồ), để thay ảnh thật một cách an toàn | |
| 11 | **Bộ đánh giá** | Một tập 10–15 yêu cầu mẫu; đo: có hỏi đủ không, lint sạch không, ký hiệu khớp không, user chọn option thứ mấy | |
| 12 | **Chart theo dữ liệu thật** | Mở rộng nhánh chart bằng các mẫu học từ bộ dữ liệu (ROC nhiều site, forest plot, ribbon) | cây loại figure |
| 13 | **Vòng tự review** | Chạy ba vòng (đúng, đẹp, đúng ý) sau mỗi lần dựng; sinh bảng review; `build.py` ghi `review_log.md`; có chế độ gọi agent độc lập cho vòng 1 | lint, bảng ký hiệu, profile |
| 14 | **Tiếp nhận nguồn nội dung** | Câu hỏi xin paper, mô tả hoặc codebase; ghi mức tin cậy của từng dòng trong bảng ký hiệu; đánh dấu giả định | `notation-and-sources.md` |
| 15 | **Khóa ngữ cảnh profile** | Thêm vào `style_profile.py` các khóa `content_source`, `images` (A/B/C/D), `criteria` (danh sách tiêu chí của user), `min_pt`; `missing` liệt kê cả các khóa này | `style_profile.py` |
| 16 | **Gộp hoặc phân vai hai skill** | Hoặc gộp `paper-method-figure` vào skill này, hoặc sửa phần mô tả của hai skill sao cho không cùng nhận một yêu cầu | |

Đề xuất tách skill con ở bản trước là **figure-style-library** (1), **figure-option-generator** (5), **figure-image-sourcing** (6), **paper-notation-audit** (7). Nên làm chậm lại: mỗi skill con có phần mô tả riêng và có thể nhận nhầm yêu cầu, như đang xảy ra với `paper-method-figure` (B10). Đề xuất: giữ một skill, đặt các phần này thành file tham chiếu và script trong skill. **Đã quyết định (C6.6): không tách skill con**, kể cả paper-notation-audit; rà ký hiệu toàn bài sẽ là một file tham chiếu và một script trong skill.

### C4. Chính sách ảnh và bản quyền

Mặc định là an toàn: **không chọn thì dùng schematic.**

| Lựa chọn của user | Skill làm gì | Điều kiện |
| --- | --- | --- |
| **A. Ảnh của chính user** | Dùng nguyên, giữ độ phân giải gốc | Hỏi: ảnh do ai tạo, lấy từ đâu, có phải do AI sinh không, có dữ liệu bệnh nhân không. Ghi vào bảng nguồn. Ảnh y khoa: kiểm đã ẩn danh |
| **B. Tìm ảnh thật có giấy phép mở** | Tìm, đọc giấy phép, chỉ đưa vào bản chính khi giấy phép cho phép tái sử dụng (CC BY, CC0, public domain, hoặc tương đương) | Ghi tác giả, nguồn, giấy phép, link; sinh sẵn dòng ghi công cho caption |
| **C. Schematic (mặc định)** | Vẽ hình khối đơn giản thay cho ảnh | Ghi rõ là minh họa sơ đồ |
| **D. Ảnh tìm được làm mẫu** | Đặt ảnh vào đúng vị trí để user hình dung, **gắn nhãn "PLACEHOLDER, chưa xác nhận giấy phép"** ngay trên ảnh và trong bảng nguồn | Chỉ dùng cho bản nháp; user phải xác nhận lại trước khi dùng thật |

**Quy trình kiểm giấy phép cho mỗi ảnh lấy từ ngoài:**

1. Tìm tuyên bố giấy phép ở trang nguồn (bài báo, kho dữ liệu, trang ảnh).
2. Phân loại:
   - **Mở, đã xác nhận** → dùng được; ghi công theo yêu cầu của giấy phép.
   - **Không tìm thấy giấy phép** → chỉ được làm placeholder (lựa chọn D). Skill nói rõ: "Mình không tìm thấy giấy phép của ảnh này. Bạn cần tự xác nhận quyền sử dụng trước khi nộp." và chờ user xác nhận.
   - **Có bản quyền, không cho tái sử dụng** → cảnh báo: "Ảnh này có bản quyền (nguồn, chủ sở hữu). Dùng trong bài cần xin phép chủ sở hữu." Không đưa vào bản chính; đề xuất schematic hoặc ảnh mở tương đương.
3. Không bao giờ gỡ watermark, cắt bỏ dòng ghi công, hay sửa ảnh để che nguồn.

**Bảng nguồn ảnh** giao kèm mọi hình (`image_sources.md`):

| Vị trí trong hình | File | Nguồn | Tác giả/chủ sở hữu | Giấy phép | Trạng thái | Dòng ghi công |
| --- | --- | --- | --- | --- | --- | --- |
| panel a, cột 1 | … | … | … | CC BY 4.0 | đã xác nhận | … |
| panel b | … | … | chưa rõ | chưa tìm thấy | **placeholder, cần user xác nhận** | |

**Luật bổ sung:**

- Ảnh do AI sinh: ghi rõ; nhắc user rằng nhiều nhà xuất bản không nhận ảnh AI.
- Ảnh người thật: không dùng ảnh nhận diện được cá nhân khi chưa có đồng ý; ảnh bệnh nhân phải ẩn danh.
- Figure của bài khác: chỉ học style, không chèn lại, trừ khi giấy phép cho phép và có ghi công.
- Giấy phép CC BY của bài báo không phải lúc nào cũng phủ mọi ảnh trong figure. Caption ghi "adapted from", "reproduced with permission" hoặc © thì phần đó thuộc chủ khác; trong bộ dữ liệu có 8 hình như vậy. Đánh dấu và không dùng chúng làm thumbnail.
- Skill không phải luật sư: nó báo những gì tìm thấy, quyết định cuối và trách nhiệm xin phép thuộc về tác giả.

### C5. Lộ trình

| Giai đoạn | Việc | Tiêu chí xong |
| --- | --- | --- |
| **1. Nền** | Hồ sơ venue dạng dữ liệu (C3.4); cổng hỏi có kiểm tra (C3.9, C3.15); chính sách ảnh + bảng nguồn (C4); câu hỏi ảnh và câu hỏi nguồn nội dung trong intake (C3.14); vòng tự review (C3.13); phân vai hai skill (C3.16); **bộ đánh giá bản nhỏ** (C3.11): 5 yêu cầu mẫu và các hình thử cho lint, chạy lại sau mỗi thay đổi để giữ các điểm mạnh ở mục A | Lint cảnh báo đúng khi vượt chuẩn Nature/IEEE; build chính thức bị chặn khi thiếu câu trả lời; mọi hình có `image_sources.md` và `review_log.md`; bảng ký hiệu có cột mức tin cậy; bộ đánh giá nhỏ chạy sạch |
| **2. Thư viện** | User chấm khoảng 50 hình để hiệu chỉnh nhãn chất lượng (C1); thêm `licence`, `aspect`, `n_panels`; đo cỡ chữ và font từ 17 PDF vector; chỉ mục tra cứu; thẻ style theo loại figure; theme và style preset có số đo | Hỏi "method figure, Nature" trả về ≥ 4 thẻ style có số hình làm căn cứ; có số mức đồng ý giữa user và agent |
| **3. Bố cục** | Bộ mẫu bố cục tham số hóa (C3.2) cho 6–8 nhóm layout phổ biến nhất trong cây; style preset tách màu (C3.3) | Dựng lại Figure 19.1 bằng ≥ 5 bố cục **khác cấu trúc**, không viết tọa độ tay |
| **4. Options** | Bộ sinh option hai vòng (C3.5); một pptx và một drawio nhiều trang; chế độ sáng tạo (C3.8) | Từ một mô tả nội dung ra 3–5 option sạch lint trong một lần chạy |
| **5. Đúng** | Rà ký hiệu toàn bài (C3.7); bộ schematic (C3.10) | Chạy trên Chapter 19 ra bảng ký hiệu chung và danh sách chỗ lệch có số trang |
| **6. Đo** | Bộ đánh giá đầy đủ (C3.11, 10–15 yêu cầu); thử với 2–3 người dùng thật, trên cả Windows | Có số: tỷ lệ phiên hỏi đủ, số lần hỏi trước bản nháp đầu, số vòng chỉnh trung bình |

Giai đoạn 1 không cần bộ dữ liệu, làm ngay được. Dữ liệu cho giai đoạn 2–4 đã có (mục D), chỉ còn bước hiệu chỉnh với user.

### C6. Các quyết định (đã chốt ngày 17/12/2026)

| # | Câu hỏi | Quyết định | Đã đưa vào skill ở đâu |
| --- | --- | --- | --- |
| 1 | Định dạng bộ dữ liệu | Schema C1 theo đúng file đã sinh | `assets/library/kept_figures.csv`, `stats.json`, `references/figure-taxonomy.md` |
| 2 | Giấy phép bộ dữ liệu | Toàn bộ là CC BY. Không đóng gói ảnh vào skill, chỉ đóng gói nhãn; hiện ảnh thì kèm dòng ghi công; không hiện các hình có phần của bên khác (`third_party`) | `style_library.py show`, `THIRD_PARTY.md` |
| 3 | Mức tự động khi tìm ảnh | **Hỏi user.** Câu hỏi ảnh nằm trong lần hỏi 1; chỉ tìm ảnh khi user chọn "tìm ảnh mở" hoặc "placeholder" | `references/image-sourcing.md`, `intake-ask-first.md` |
| 4 | Số option mặc định | **3–5** mỗi vòng (layout trước, màu và style sau) | `intake-ask-first.md`, `SKILL.md` mục 1 |
| 5 | Chữ to so với trần 7 pt của Nature | Mặc định theo venue (dựng 6–7 pt). User muốn to hơn thì làm, báo cái giá một lần và lưu `text_pt` vào profile; lint vẫn báo `[venue]` | `venue-specs.md`, `venues.json`, `lint_figure.py --venue` |
| 6 | Tách skill con | **Không.** Một skill; thư viện style, venue, ảnh và review là file tham chiếu và script trong skill | |
| 7 | Gộp `paper-method-figure` | **Gộp.** Mọi nội dung của nó đã có trong skill này (figkit, checklist, luật thiết kế, hai câu hướng dẫn). Phần mô tả của skill này nhận thêm các cụm từ kích hoạt tiếng Việt. Ví dụ MERIT gắn với một bài cụ thể nên không chép sang. User cần tắt hoặc xóa `paper-method-figure` trong phần cài đặt skill | `SKILL.md` (description) |

---

## D. Bộ dữ liệu figure: đã có gì và cho thấy gì

**Nguồn:** bài open access CC BY trên Europe PMC, ảnh lấy từ PMC OA dataset trên AWS S3; chỉ bài AI y khoa có từ khóa trong tiêu đề hoặc tóm tắt. Thư mục `figure_collector_kit/` chứa script cào, phân loại và dựng thư viện.

| Thư viện | Số hình | Nguồn | Trạng thái |
| --- | --- | --- | --- |
| `figure_library/` | 1.231 (method, overview, kết quả, định tính…) | Nature-family 405, Sci Rep 323, IEEE 503 | đã review và phân loại 4 chiều; giữ 152 (12%) |
| `figure_library_charts/` | 542 chart | Nat Med 464, Nat Biomed Eng 78 | đã review; giữ 76 (14%); thêm 2 chiều riêng cho chart: loại chart (44 loại), style chart |
| `figs_medical_ai/papers/` | 17 bài full text (PDF + XML) | Nature, IEEE | chưa đo; dùng để lấy cỡ chữ và font từ PDF vector |

**Những gì dữ liệu cho thấy** (thư viện 1.231 hình; số đầy đủ trong `figure_library/REPORT.md`):

- **Tạp chí quyết định nhiều.** Tỉ lệ giữ: Nature flagship (Nat Med, Nat Biomed Eng, Nat Mach Intell, Nat Methods) 28%, IEEE Transactions 23%, Nature portfolio 16%, Sci Rep 11%, IEEE khác 5%. Nên lấy thẻ style mặc định từ Nature flagship và IEEE Transactions, không từ tạp chí open access đại trà.
- **Lý do loại hay gặp nhất:** không có gì đáng học 707, thô 319, quá tải 275, màu không hợp 220, đơn điệu 128, độ phân giải thấp 123. "Quá tải" và "màu không hợp" là hai lỗi skill phải chặn ở vòng review 2.
- **Màu:** `multi.rainbow` giữ 0%, `multi.bold` 1%; `tint.sections` 35%, `neutral.accent` 26%, `multi.muted` 26%. Điều này xác nhận luật "tối đa hai điểm nhấn" và "màu theo vai trò" bằng số liệu.
- **Style:** `illus.scientific` 67%, `flat.card` 53%, `hybrid` 31%.
- **Layout cho sơ đồ:** `flow.chevron` 57%, `flow.cycle` 38%, `comp.columns` 21%, `branch.tree` 2%. Các layout hay gặp nhất trong hình được giữ là `comp.panels_abc`, `comp.columns`, `comp.rows`, `matrix.small_multiples` và `flow.lr`; nên ưu tiên các nhóm này cho bộ mẫu bố cục C3.2.
- **Loại hình:** concept (C) giữ 39%, method (M) 18%, chart (D) 6% (trong thư viện này chart thường thô; vì vậy đã cào thêm thư viện chart riêng).
- **Hình mẫu điểm 5:** F1206, F0007, F0393, F1165, F0010, F0206, F0593, F0596, F1203, F0932.

**Những gì thư viện chart cho thấy** (542 hình; số đầy đủ trong `figure_library_charts/REPORT.md`). Bảng dưới là tỉ lệ hình dùng mỗi đặc điểm, so giữa hình được giữ và hình bị loại; đây là căn cứ cho luật mặc định của nhánh chart:

| Đặc điểm | Hình giữ | Hình loại | Luật cho skill |
| --- | --- | --- | --- |
| mật độ cân đối | 68% | 19% | mặc định; chặn hình dày đặc ở vòng review 2 |
| dày đặc (`dens.packed`) | 16% | 48% | cảnh báo |
| khung trục kín 4 cạnh (`axes.boxed`) | 21% | 54% | mặc định bỏ khung trên và phải (giữ 47% so với loại 22%) |
| nhãn đặt trực tiếp lên đường hoặc cột | 32% | 4% | ưu tiên hơn hộp chú giải (hộp chú giải: 19% so với 21%, không phân biệt được) |
| dùng chung trục giữa các panel | 21% | 0% | mặc định cho small multiples |
| chú giải chung cho cả hình | 20% | 3% | mặc định khi có từ 2 panel |
| tô nổi phương pháp đề xuất, còn lại để xám | 16% | 2% | mặc định cho chart so sánh phương pháp |
| sắc độ tăng dần cho biến có thứ tự | 24% | 3% | mặc định cho thiết lập có thứ tự (số shot, liều, năm) |
| cặp màu đậm/nhạt | 15% | 2% | dùng cho dữ liệu ghép cặp (trước/sau, trong/ngoài viện) |

Theo loại chart: ridgeline, raincloud, bubble và radar ít gặp nhưng hay được giữ; grouped bar (7%), Kaplan–Meier (9%) và ROC (12%) hay gặp nhưng thường làm thô. Đây là các mẫu cần làm kỹ nhất trong `research_figures.py`. Hình mẫu điểm 5: C0226, C0243, C0043, C0092, C0041, C0439, C0221, C0383.

**Giới hạn:** chỉ có bài AI y khoa năm 2022–2026, phần lớn năm 2026; phần IEEE chủ yếu là tạp chí open access; nhãn do agent gán, chưa có người chấm; không đo được cỡ chữ từ ảnh raster.

---

## E. Đã làm trong skill (17/12/2026, đóng gói thành `paper-figures.skill`)

| Roadmap | Tính năng | File |
| --- | --- | --- |
| C3.4 | Hồ sơ venue dạng dữ liệu; lint và chart đọc được | `scripts/venues.json`, `references/venue-specs.md`, `lint_figure.py --venue`, `research_figures.apply_venue()` |
| C3.9, C3.15 | Cổng hỏi có kiểm tra: `build.py --final` từ chối khi profile thiếu câu trả lời bắt buộc, trừ khi có `--unattended`; profile có thêm `content_source`, `images`, `criteria`, `text_pt` | `build.py`, `style_profile.py` |
| C2 | Tối đa 2 lần hỏi trước bản nháp đầu; lần 1 gộp tối đa 4 câu; 3–5 option; chế độ sáng tạo | `references/intake-ask-first.md`, `SKILL.md` |
| C4, C3.6 | Chính sách ảnh và bảng nguồn ảnh; `build.py` tạo sẵn `image_sources.md` | `references/image-sourcing.md` |
| C3.13 | Vòng tự review 2–3 vòng; `build.py` tạo sẵn `review_log.md` | `references/self-review.md` |
| C3.14 | Cột mức tin cậy trong bảng ký hiệu | `references/notation-and-sources.md` |
| C3.1, C1 | Thư viện style: 228 hình được giữ, thống kê 1.773 hình, thẻ style, tỉ lệ giữ, đặc điểm chart | `scripts/style_library.py`, `assets/library/`, `references/figure-library-findings.md` |
| C3.12 | Mặc định chart theo số liệu (bỏ khung trên/phải, nhãn trực tiếp, trục chung, tô nổi phương pháp đề xuất, sắc độ cho biến có thứ tự) | `references/branch-charts.md` mục 4b |
| A10 | Phần y khoa: bỏ câu "chưa từng khảo sát", sửa khổ 1,5 cột, thêm bài học về sơ đồ bệnh nhân | `references/medical-figures.md` |
| B9 | Lint đo chữ theo đúng font; sửa cách đếm cảnh báo | `scripts/lint_figure.py` |
| (mới) | `check_drawio.py` lỗi cú pháp trên Python < 3.12 (build dừng giữa chừng); đã sửa | `scripts/check_drawio.py` |
| (mới) | Không có LibreOffice trên macOS: `build.py` vẫn tạo ảnh xem trước và bản xám từ `.drawio` | `scripts/render_preview.py`, `build.py` |
| (mới) | Demo: hình mô tả quá trình làm skill, dựng bằng chính skill, kèm bảng ký hiệu và nhật ký review | `demo/` |
| C3.16 | Gộp `paper-method-figure` | `SKILL.md` |
| | Đổi tên skill thành `paper-figures`, thay cho `paper-figures-share` và `paper-method-figure`; file cuối: `paper-figures.skill` | `SKILL.md`, `README.md` |

Chưa làm: bộ mẫu bố cục tham số hóa (C3.2), style preset tách khỏi màu (C3.3), bộ sinh option tự động (C3.5), rà ký hiệu toàn bài (C3.7), bộ schematic (C3.10), bộ đánh giá (C3.11), hiệu chỉnh nhãn chất lượng với user (C1), đo cỡ chữ từ 17 PDF vector.

## F. Các thay đổi so với bản roadmap trước (17/12/2026)

| Mục | Bản trước | Bản này | Căn cứ |
| --- | --- | --- | --- |
| C2 bước 4, IEEE cỡ chữ | khoảng 8–10 pt | khoảng 9–10 pt | IEEE "Resolution and Size": "approximately 9-10 point when viewed at full size" |
| C2 bước 4, IEEE font | Times, Helvetica, Arial "và vài font khác" | Helvetica, Times New Roman, Arial, Cambria, Symbol | IEEE "File Formatting" |
| C2 bước 4, IEEE nhãn panel | (a), (b) như một chuẩn | IEEE không quy định; hỏi user | không có trên các trang IEEE |
| C2 bước 4, Nature nhãn panel | đậm, chữ thường | thêm: 8 pt, đứng | Nature "Preparing figures" |
| C2 bước 4, IEEE khác | "đọc được khi in đen trắng" | thử trên bản in xám; màu cộng hình dạng; 300/600 dpi | IEEE "Create Graphics" |
| B5 (ảnh) | "chưa có chính sách" | có luật, chưa có cơ chế | `SKILL.md` mục 4, checklist mục 12 |
| B (mới) | | B9 lint đo chữ sai; B10 hai skill chồng nhau; IEEE chưa có trong skill | đọc `lint_figure.py`, `figkit.py`, danh sách skill đã cài |
| B (đánh số) | thứ tự 1, 2, 3, 4, 9, 5, 6, 7, 8 | đánh số lại | |
| C1 schema | trường và tên nhóm giả định | khớp file thật; nêu rõ trường nào đo được, trường nào không | `labels.csv`, `TAXONOMY.md` |
| C1 luật học | | thêm: thiên lệch IEEE open access, hiệu chỉnh nhãn với user, phạm vi y khoa | thống kê bộ dữ liệu |
| C2 | 7 bước có hỏi, nối tiếp nhau | tối đa 2 lần hỏi trước bản nháp đầu tiên | cổng hiện tại đã có 13 câu |
| C3 | 14 tính năng; tách 4 skill con | thêm C3.15, C3.16; chỉ tách paper-notation-audit | rủi ro nhận nhầm yêu cầu |
| C5 | bộ đánh giá ở giai đoạn 6 | bản nhỏ đưa lên giai đoạn 1 | bảo vệ các điểm mạnh ở mục A ngay từ đầu |
| C6 | 6 câu mở | câu 1 và 2 đã trả lời; thêm câu 7 | mục D |
| A10 | thay phần 10 bài bằng số đo mới | bổ sung, không thay | 10 bài có số đo cỡ chữ từ vector mà ảnh không có |
| Phân tầng tạp chí | IEEE Transactions 13% | 23% | `classify_figures.py` xếp nhầm "IEEE J Transl Eng Health Med" vào Transactions vì khớp chuỗi "Trans"; đã sửa và dựng lại `REPORT.md` |
| Code | | `lint_figure.py` đo bằng đúng font của nhãn (Arial/Helvetica hoặc Times), có thêm đường dẫn font trên macOS | thử: nhãn Arial rộng 122 pt trong ô 116 pt: lint cũ ước lượng 135 pt cho cả nhãn Arial lẫn nhãn Times nên báo tràn cả hai; lint mới chỉ báo nhãn Arial. 5 hình ví dụ của skill vẫn sạch |
