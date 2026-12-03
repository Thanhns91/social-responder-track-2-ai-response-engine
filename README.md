# Bảng 2 · AI Response Engine

Một khán giả hỏi về giá gói xem hoặc lịch phát một tập phim. Hãy xây dựng trợ lý trả lời theo thông tin LumaPlay có tại thời điểm người xem hỏi, kể cả khi câu hỏi nối tiếp chỉ nhắc “tập đó”.

[Đọc đề và yêu cầu M1–M4](DE_THI.md) · [Đề gốc trên Drive](https://docs.google.com/document/d/13XShPwM5Nm70iskd1OFC1klLJSwi159Y/edit?usp=drivesdk&ouid=117228288404188032702&rtpof=true&sd=true)

## Bài giải và cách chạy

Bộ truy xuất dùng mã phim, tên phim, tập và ngữ cảnh hội thoại để chọn phiên bản nguồn đang có hiệu lực. Phản hồi chứa ai_response, sources, response_confidence và suggested_action. Khi thiếu dữ kiện, hệ thống hỏi lại hoặc chuyển hỗ trợ. Nguồn QA có dạng QA:<STT>, lịch phát trích mã SCH và thông tin phim trích KB hoặc mã phim. Phương pháp dựa trên quy tắc, khả năng hiểu cách diễn đạt mới có giới hạn.

Dùng Python 3.8 trở lên. Chạy từ thư mục repo:

```sh
python -m unittest -v
python solution.py --limit 3
python solution.py --batch --out results.jsonl
python solution.py --serve --port 8000
```

Mở http://127.0.0.1:8000/examples để xem đầu vào mẫu. Trong cửa sổ PowerShell thứ hai, gửi một mẫu tới API:

```powershell
$event = @(Invoke-RestMethod http://127.0.0.1:8000/examples)[0]
$body = [Text.Encoding]::UTF8.GetBytes(($event | ConvertTo-Json -Depth 8))
Invoke-RestMethod http://127.0.0.1:8000/process -Method Post -ContentType "application/json; charset=utf-8" -Body $body
```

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

Kiểm thử nghiệp vụ nằm trong test_solution.py. API nhận sự kiện mới để giám khảo chọn ca demo.

[Hướng dẫn kết nối HKT của BTC](https://docs.google.com/document/d/1xjhNESDRJasYP-oxp3lHQFMjfT-BTvKX/edit).

Workbook tham chiếu: [Films](https://drive.google.com/file/d/12NgRmltAJ3hVwlmQBdt1bzlEH_yBdmj5/view?usp=drivesdk) · [Activity](https://docs.google.com/spreadsheets/d/1LnE3dHFiOa8kiAUtEg812qaZGXVby0pH/edit?usp=drivesdk&ouid=117228288404188032702&rtpof=true&sd=true)

## Kết nối HKT

Client tùy chọn cần `python -m pip install websocket-client`. Đặt HKT_URL bằng địa chỉ WebSocket đầy đủ của BTC và HKT_API_KEY bằng khóa đúng môi trường. Chạy `python hkt_client.py`. Client gửi ACK và kết quả qua cùng kết nối. Kiểm tra cấu trúc output với cấu hình chấm của BTC trước phiên Official.
