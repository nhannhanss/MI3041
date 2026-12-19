# GPA và bốn yếu tố học tập — kết quả hồi quy OLS đơn biến

Trong mẫu mô phỏng gồm 200 sinh viên, **số giờ tự học mỗi tuần có liên hệ tuyến tính mạnh nhất với GPA**. Riêng biến này giải thích được 27,73% biến thiên GPA trong mẫu. Tỷ lệ hoàn thành bài tập giải thích được 8,33% và tỷ lệ chuyên cần giải thích được 7,35%; cả ba mối liên hệ này đều có chiều dương và có ý nghĩa thống kê ở mức 5%. Riêng số giờ ngủ mỗi đêm chỉ giải thích được 0,62% biến thiên GPA và chưa có ý nghĩa thống kê ở mức 5% trong mô hình đơn biến (p = 0,2686).

## 1. Kết quả của bốn mô hình

Mỗi dòng là một mô hình OLS riêng, với GPA trên thang 4 là biến phụ thuộc. Trong mỗi phương trình, X chỉ biến ghi ở đầu dòng. Với hai biến tỷ lệ, nhập 80 cho mức 80%.

| Biến X | Phương trình dự báo GPA | Tương quan mẫu r | R² | Độ lệch chuẩn phần dư (điểm GPA) |
|---|---|---:|---:|---:|
| Giờ tự học mỗi tuần | ŷ = 2,0792 + 0,0553 × X | 0,5266 | 27,73% | 0,481 |
| Tỷ lệ chuyên cần (%) | ŷ = 0,3779 + 0,0299 × X | 0,2711 | 7,35% | 0,544 |
| Tỷ lệ hoàn thành bài tập (%) | ŷ = 1,5361 + 0,0172 × X | 0,2887 | 8,33% | 0,541 |
| Giờ ngủ mỗi đêm (giờ) | ŷ = 2,5707 + 0,0494 × X | 0,0786 | 0,62% | 0,564 |

**Đối chiếu dữ liệu.** Cả bốn mô hình được tính lại từ cùng tệp CSV. Notebook giờ tự học đang lưu phương trình ŷ = 2,1447 + 0,0517 × X với R² = 29,40%. Khi áp dụng cùng công thức cho CSV hiện tại, kết quả là ŷ = 2,0792 + 0,0553 × X với R² = 27,73%. Báo cáo và dự báo bên dưới dùng kết quả tính lại. Ba mô hình còn lại khớp với kết quả đã lưu trong notebook. [Dữ liệu sinh viên](../../dataset/sinh_vien.csv) · [Giờ tự học](OLS_gio_tu_hoc.ipynb) · [Chuyên cần](OLS_chuyen_can_pct.ipynb) · [Hoàn thành bài tập](OLS_hoan_thanh_bai_pct.ipynb) · [Giờ ngủ mỗi đêm](OLS_gio_ngu_dem.ipynb)

## 2. Kiểm định và phân tích

Kiểm định Pearson hai phía xét giả thuyết H₀ rằng hệ số tương quan tổng thể ρ bằng 0. Trong hồi quy đơn có hệ số chặn, kiểm định này cho cùng thống kê t và p-value với kiểm định hệ số góc bằng 0. Kiểm định Fisher cho F = t², với bậc tự do (1, 198).

| Biến X | Khoảng tin cậy 95% cho hệ số góc | t (198 bậc tự do) | F | p-value |
|---|---:|---:|---:|---:|
| Giờ tự học mỗi tuần | [0,0428; 0,0678] | 8,7164 | 75,9757 | 1,15 × 10⁻¹⁵ |
| Tỷ lệ chuyên cần | [0,0150; 0,0448] | 3,9627 | 15,7032 | 0,000103 |
| Tỷ lệ hoàn thành bài tập | [0,0092; 0,0252] | 4,2427 | 18,0003 | 0,0000339 |
| Giờ ngủ mỗi đêm | [-0,0384; 0,1373] | 1,1094 | 1,2308 | 0,2686 |

- **Giờ tự học.** Chênh lệch 5 giờ tự học mỗi tuần tương ứng với chênh lệch khoảng 0,28 điểm GPA dự đoán. Mô hình này có R² cao nhất và độ lệch chuẩn phần dư thấp nhất trong bốn mô hình. Ngay cả ở cùng một mức giờ tự học, GPA cá nhân vẫn phân tán quanh đường hồi quy.
- **Chuyên cần.** Mức chuyên cần cao hơn 10 điểm phần trăm tương ứng với GPA dự đoán cao hơn khoảng 0,30 điểm. Mối liên hệ có ý nghĩa thống kê, nhưng phần biến thiên GPA mà riêng chuyên cần giải thích được chỉ là 7,35%.
- **Hoàn thành bài tập.** Mức hoàn thành cao hơn 10 điểm phần trăm tương ứng với GPA dự đoán cao hơn khoảng 0,17 điểm. R² của mô hình này cao hơn chuyên cần khoảng 0,98 điểm phần trăm. Hệ số góc phản ánh mức thay đổi GPA theo đơn vị của X, còn R² cho biết đường hồi quy giải thích được bao nhiêu biến thiên GPA trên toàn mẫu.
- **Giờ ngủ mỗi đêm.** Hệ số góc ước lượng là 0,0494 điểm GPA/giờ, nhưng khoảng tin cậy 95% là [-0,0384; 0,1373] (chứa 0) và p-value = 0,2686 > 0,05. Trong hồi quy đơn biến, chưa đủ bằng chứng ở mức 5% để khẳng định riêng số giờ ngủ có liên hệ tuyến tính với GPA; mô hình chỉ giải thích được 0,62% biến thiên GPA và có độ lệch chuẩn phần dư cao nhất (0,564 điểm).

## 3. Dự báo GPA

Các ví dụ dùng hai mức X nằm trong phạm vi quan sát của từng biến. Dự báo được tính bằng hệ số OLS trước khi làm tròn. Cột cuối là khoảng dự báo 95% theo mô hình cho **một sinh viên mới ở mức X ban đầu**.

| Mô hình | Mức X ban đầu → mức so sánh | GPA dự đoán ban đầu | GPA dự đoán ở mức so sánh | Chênh lệch GPA | Khoảng dự báo cá nhân 95% ở mức ban đầu |
|---|---|---:|---:|---:|---:|
| Giờ tự học | 15 → 20 giờ/tuần | 2,91 | 3,19 | +0,28 | [1,96; 3,86] |
| Chuyên cần | 80% → 90% | 2,77 | 3,07 | +0,30 | [1,69; 3,85] |
| Hoàn thành bài tập | 80% → 90% | 2,91 | 3,08 | +0,17 | [1,84; 3,98] |
| Giờ ngủ mỗi đêm | 6 → 8 giờ/đêm | 2,87 | 2,97 | +0,10 | [1,75; 3,98] |

Ví dụ, với sinh viên tự học 15 giờ/tuần, mô hình dự báo GPA khoảng **2,91**. Khoảng dự báo cá nhân **[1,96; 3,86]** rộng vì sinh viên có cùng số giờ tự học vẫn khác nhau về các yếu tố liên quan đến GPA. Các khoảng này dựa trên giả định của hồi quy tuyến tính và chưa được kiểm tra trên mẫu độc lập.

Bốn phương trình đưa ra bốn dự báo riêng theo thông tin đầu vào tương ứng (riêng mô hình giờ ngủ mỗi đêm chưa có ý nghĩa thống kê ở mức 5% nên dự báo đơn biến chỉ mang tính minh họa). Muốn ước lượng GPA khi biết đồng thời cả bốn yếu tố, cần một mô hình hồi quy bội. Các chênh lệch trên mô tả mối liên hệ trong dữ liệu mô phỏng và chưa cho phép kết luận rằng việc thay đổi một hành vi sẽ làm GPA của một sinh viên tăng đúng số điểm dự báo.
