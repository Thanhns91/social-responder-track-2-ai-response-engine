# Bảng 2 · AI Response Engine

Một khán giả hỏi về giá gói xem hoặc lịch phát một tập phim. Hãy xây dựng trợ lý trả lời theo thông tin LumaPlay có tại thời điểm người xem hỏi, kể cả khi câu hỏi nối tiếp chỉ nhắc “tập đó”.

[Đọc đề và yêu cầu M1–M4](DE_THI.md) · [Đề gốc trên Drive](https://docs.google.com/document/d/13XShPwM5Nm70iskd1OFC1klLJSwi159Y/edit?usp=drivesdk&ouid=117228288404188032702&rtpof=true&sd=true)

## Chạy thử

Dùng Python 3.8 trở lên. Từ thư mục repo, chạy:

```sh
python starter.py --limit 3
python -m unittest -v
```

Lệnh đầu đọc ba đầu vào thật dưới dạng JSON. Khi đã cài đặt hàm `process`, chạy `python starter.py --run --limit 3` để xem đầu ra của đội.

## Dữ liệu dùng cho bảng thi

| File CSV | Số dòng |
|---|---:|
| [Films](data/Films.csv) | 540 |
| [Episodes](data/Episodes.csv) | 3,097 |
| [Knowledge](data/Knowledge.csv) | 3,663 |
| [Schedule_History](data/Schedule_History.csv) | 3,098 |
| [QA](data/QA.csv) | 21 |
| [Brand_Policy](data/Brand_Policy.csv) | 12 |
| [Social_Events](data/Social_Events.csv) | 1,700 |

Dữ liệu trích từ các workbook trong thư mục Học Sinh của BTC. CSV dùng UTF-8, giữ tên cột, ô trống và thời gian GMT+7.

Các sự kiện đã lọc theo `ANALYZED_ONLY`. Kiểm tra hiệu lực của nguồn tại `created_at`; khi `valid_to` trống, nguồn chưa có mốc kết thúc.

## Bản nộp

Hoàn thành bốn mô-đun trong đề, bổ sung kiểm thử nghiệp vụ và hướng dẫn chạy API hoặc dashboard. Chuẩn bị demo trực tiếp với ba ca BTC chọn.

[Hướng dẫn kết nối HKT của BTC](https://docs.google.com/document/d/1xjhNESDRJasYP-oxp3lHQFMjfT-BTvKX/edit).

Workbook tham chiếu: [Films](https://drive.google.com/file/d/12NgRmltAJ3hVwlmQBdt1bzlEH_yBdmj5/view?usp=drivesdk) · [Activity](https://docs.google.com/spreadsheets/d/1LnE3dHFiOa8kiAUtEg812qaZGXVby0pH/edit?usp=drivesdk&ouid=117228288404188032702&rtpof=true&sd=true)
