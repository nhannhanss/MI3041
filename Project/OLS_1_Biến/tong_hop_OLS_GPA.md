# GPA và bốn yếu tố học tập — kết quả hồi quy OLS đơn biến

Trong mẫu mô phỏng gồm 200 sinh viên, **số giờ tự học mỗi tuần có liên hệ tuyến tính mạnh nhất với GPA**. Riêng biến này giải thích được 27,73% biến thiên GPA trong mẫu. Ba yếu tố còn lại là tỷ lệ hoàn thành bài tập (8,33%), tỷ lệ chuyên cần (7,35%) và việc tham gia học nhóm định kỳ (biến giả $D \in \{0, 1\}$, giải thích 6,25%) đều có liên hệ dương và có ý nghĩa thống kê rất cao ở mức 5% ($p < 0{,}0004$).

## 1. Kết quả của bốn mô hình

Mỗi dòng là một mô hình OLS riêng, với GPA trên thang 4 là biến phụ thuộc. Trong mỗi phương trình, $X$ (hoặc biến giả $D \in \{0, 1\}$ cho học nhóm) chỉ biến ghi ở đầu dòng. Với hai biến tỷ lệ, nhập 80 cho mức 80%; với học nhóm, nhập $D = 1$ cho `Có` và $D = 0$ cho `Không`.

| Biến X | Phương trình dự báo GPA | Tương quan mẫu r | R² | Độ lệch chuẩn phần dư (điểm GPA) |
|---|---|---:|---:|---:|
| Giờ tự học mỗi tuần | ŷ = 2,0792 + 0,0553 × X | 0,5266 | 27,73% | 0,481 |
| Tỷ lệ chuyên cần (%) | ŷ = 0,3779 + 0,0299 × X | 0,2711 | 7,35% | 0,544 |
| Tỷ lệ hoàn thành bài tập (%) | ŷ = 1,5361 + 0,0172 × X | 0,2887 | 8,33% | 0,541 |
| Học nhóm định kỳ (biến giả D ∈ {0, 1}) | ŷ = 2,7625 + 0,2820 × D | 0,2499 | 6,25% | 0,547 |

**Đối chiếu dữ liệu.** Cả bốn mô hình được tính và đối chiếu thống nhất từ cùng tệp CSV và khớp với kết quả trong từng sổ tay tương ứng: [Dữ liệu sinh viên](../../dataset/sinh_vien.csv) · [Giờ tự học](OLS_gio_tu_hoc.ipynb) · [Chuyên cần](OLS_chuyen_can_pct.ipynb) · [Hoàn thành bài tập](OLS_hoan_thanh_bai_pct.ipynb) · [Học nhóm](OLS_hoc_nhom.ipynb)

## 2. Kiểm định và phân tích

Kiểm định Pearson hai phía xét giả thuyết $H_0$ rằng hệ số tương quan tổng thể $\rho$ bằng 0. Trong hồi quy đơn có hệ số chặn, kiểm định này cho cùng thống kê $t$ và $p$-value với kiểm định hệ số góc bằng 0. Kiểm định Fisher cho $F = t^2$, với bậc tự do $(1, 198)$.

| Biến X | Khoảng tin cậy 95% cho hệ số góc | t (198 bậc tự do) | F | p-value |
|---|---:|---:|---:|---:|
| Giờ tự học mỗi tuần | [0,0428; 0,0678] | 8,7164 | 75,9757 | 1,15 × 10⁻¹⁵ |
| Tỷ lệ chuyên cần | [0,0150; 0,0448] | 3,9627 | 15,7032 | 0,000103 |
| Tỷ lệ hoàn thành bài tập | [0,0092; 0,0252] | 4,2427 | 18,0003 | 0,0000339 |
| Học nhóm định kỳ (D) | [0,1289; 0,4352] | 3,6320 | 13,1913 | 0,000358 |

- **Giờ tự học.** Chênh lệch 5 giờ tự học mỗi tuần tương ứng với chênh lệch khoảng 0,28 điểm GPA dự đoán. Mô hình này có $R^2$ cao nhất và độ lệch chuẩn phần dư thấp nhất trong bốn mô hình. Ngay cả ở cùng một mức giờ tự học, GPA cá nhân vẫn phân tán quanh đường hồi quy.
- **Chuyên cần.** Mức chuyên cần cao hơn 10 điểm phần trăm tương ứng với GPA dự đoán cao hơn khoảng 0,30 điểm. Mối liên hệ có ý nghĩa thống kê, nhưng phần biến thiên GPA mà riêng chuyên cần giải thích được chỉ là 7,35%.
- **Hoàn thành bài tập.** Mức hoàn thành cao hơn 10 điểm phần trăm tương ứng với GPA dự đoán cao hơn khoảng 0,17 điểm. $R^2$ của mô hình này cao hơn chuyên cần khoảng 0,98 điểm phần trăm. Hệ số góc phản ánh mức thay đổi GPA theo đơn vị của $X$, còn $R^2$ cho biết đường hồi quy giải thích được bao nhiêu biến thiên GPA trên toàn mẫu.
- **Học nhóm định kỳ (biến giả $D$).** Hệ số chặn $\hat{\beta}_0 = 2{,}7625$ đúng bằng GPA trung bình của nhóm không học nhóm ($D = 0$, $n_0 = 92$), còn hệ số góc $\hat{\beta}_1 = +0{,}2820$ đúng bằng hiệu GPA trung bình giữa nhóm có học nhóm ($3{,}0445$, $n_1 = 108$) và không học nhóm ($2{,}7625$). Khoảng tin cậy 95% là $[0{,}1289;\; 0{,}4352]$ (không chứa 0 và bao hàm tham số lý thuyết $\approx 0{,}3345$), $t = 3{,}6320$ ($F = t^2 = 13{,}1913$, $p = 3{,}58 \times 10^{-4}$ — trùng khớp đại số với kiểm định $t$ hai mẫu độc lập phương sai bằng nhau). Tuy có ý nghĩa thống kê rất cao, riêng biến giả này mới giải thích được 6,25% biến thiên GPA ($s = 0{,}547$).

## 3. Dự báo GPA

Các ví dụ dùng hai mức $X$ (hoặc hai trạng thái $D$) nằm trong phạm vi quan sát của từng biến. Dự báo được tính bằng hệ số OLS trước khi làm tròn. Cột cuối là khoảng dự báo 95% theo mô hình cho **một sinh viên mới ở mức $X$ ban đầu**.

| Mô hình | Mức X ban đầu → mức so sánh | GPA dự đoán ban đầu | GPA dự đoán ở mức so sánh | Chênh lệch GPA | Khoảng dự báo cá nhân 95% ở mức ban đầu |
|---|---|---:|---:|---:|---:|
| Giờ tự học | 15 → 20 giờ/tuần | 2,91 | 3,19 | +0,28 | [1,96; 3,86] |
| Chuyên cần | 80% → 90% | 2,77 | 3,07 | +0,30 | [1,69; 3,85] |
| Hoàn thành bài tập | 80% → 90% | 2,91 | 3,08 | +0,17 | [1,84; 3,98] |
| Học nhóm định kỳ (D) | Không (0) → Có (1) | 2,76 | 3,04 | +0,28 | [1,68; 3,85] |

Ví dụ, với sinh viên tự học 15 giờ/tuần, mô hình dự báo GPA khoảng **2,91**. Khoảng dự báo cá nhân **[1,96; 3,86]** rộng vì sinh viên có cùng số giờ tự học vẫn khác nhau về các yếu tố liên quan đến GPA. Các khoảng này dựa trên giả định của hồi quy tuyến tính và chưa được kiểm tra trên mẫu độc lập.

Cả bốn phương trình đơn biến đều có ý nghĩa thống kê ở mức 5%, nhưng từng biến riêng lẻ chỉ giải thích tối đa 27,73% biến thiên GPA với khoảng dự báo cá nhân còn rộng (1,90–2,17 điểm). Muốn ước lượng GPA chính xác hơn khi biết đồng thời nhiều yếu tố (kết hợp cả biến `gio_ngu_dem` cùng bốn biến trên), cần mở rộng sang mô hình hồi quy tuyến tính bội 5 biến (`Project/OLS_Nhiều_Biến/hoi_quy_Nbien.ipynb`). Các chênh lệch trên mô tả mối liên hệ trong dữ liệu mô phỏng và chưa cho phép kết luận rằng việc thay đổi một hành vi sẽ làm GPA của một sinh viên tăng đúng số điểm dự báo.
