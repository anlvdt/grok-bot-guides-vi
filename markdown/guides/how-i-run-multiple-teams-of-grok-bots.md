# Cách tôi điều hành nhiều nhóm Grok Bot cùng lúc

> Mỗi dự án có một kênh riêng, một đội hình bot phụ trách và một bảng Notion. Một mô hình thử nghiệm để điều phối các bot như một đội ngũ nhân sự thực thụ.

- **Chuyên mục:** Kỹ thuật
- **Ngày đăng:** 27/08/2026
- **Tác giả:** Eric Zakariasson
- **Nguồn gốc:** https://x.ai/bot/guides/how-i-run-multiple-teams-of-grok-bots
- **Bản chuyển ngữ tiếng Việt:** [Lê Ẩn](../CREDITS.md)

---

Phần lớn thời gian tôi chạy các Grok Bot của mình ở những khung chat tách biệt. Bot Coder ở một chat, Writer ở một chat khác, Researcher ở chat thứ ba. Cách đó vẫn ổn cho tới khi bạn cần xoay xở vài dự án khác nhau cùng lúc. Lúc này rất khó tách lọc tín hiệu quan trọng khỏi thông tin nhiễu và giữ cho mọi thứ đồng bộ với nhau.

Khi làm việc cùng đồng đội là con người, chúng ta thường điều phối công việc theo từng dự án. Mỗi dự án có một bản đặc tả (spec), một kế hoạch, và có thể là một kênh Slack để trao đổi. Rồi trong mỗi dự án lại chia thành các đầu việc khác nhau để từng người phụ trách.

Vì vậy tôi đã mô phỏng lại đúng mô hình đó. Mỗi dự án có một kênh Grok Bot riêng và một mục trong cơ sở dữ liệu Notion. Lưu ý rằng đây vẫn là một mô hình thử nghiệm mà tôi đang tiếp tục hoàn thiện.

**Video minh họa — Video minh họa quy trình thiết lập kênh dự án Grok Bot và đồng bộ với cơ sở dữ liệu Notion:** [Xem clip (.mp4)](../../docs/assets/videos/grok-bot-guides-how-i-run-multiple-teams-of-grok-bots-06-video-a47249eb.mp4)
> Video demo không lời ghi lại cách tác giả điều phối nhiều nhóm Grok Bot song song: mỗi dự án được mở một kênh riêng ở thanh bên kèm đội hình các bot chuyên trách và liên kết trực tiếp với hai cơ sở dữ liệu Projects và Tasks trên Notion để phân công và theo dõi tiến độ.

## Cách thiết lập

Tôi tạo hai cơ sở dữ liệu trong Notion là Projects và Tasks. Sau đó tôi tạo một bot quản lý **projects** (số nhiều) Manager. Bot này lo phần điều phối cấp cao cho các dự án và tác vụ. Nó có skill Project Ops phụ trách tạo dự án mới, mở kênh trao đổi và phân bổ đúng các bot vào nhóm. Nó chịu trách nhiệm cho phần công việc điều phối tổng thể (meta work).

Một dự án tương ứng với một kênh ở thanh bên, và trong kênh đó có cả đội ngũ bot (cùng với tôi).

![Một kênh dự án hiển thị ở thanh bên](../../docs/assets/images/how-i-run-multiple-teams-of-grok-bots__01_grok-bot-guides-how-i-run-multiple-teams-of-grok-bots-02-channel-b9dc982a.png)

![Danh sách thành viên bot trong kênh](../../docs/assets/images/how-i-run-multiple-teams-of-grok-bots__02_grok-bot-guides-how-i-run-multiple-teams-of-grok-bots-03-roster-b29d7a60.png)

Các quy tắc phân bổ nhân sự bot mà tôi đã thêm vào:

- Ưu tiên dùng lại các bot hiện có trước. Đó có thể là Coder, Researcher, Writer hoặc bất kỳ bot nào khác tôi đã định nghĩa sẵn.
- Đề xuất tối đa năm bot bên cạnh PM. Mỗi kênh bị giới hạn ở sáu bot (chỉ là một con số tùy ý tôi tự đặt ra).
- Chỉ tạo bot mới khi không có bot sẵn có nào phù hợp, và chỉ tạo sau khi tôi đồng ý. Đó có thể là một bot chuyên sâu trong một lĩnh vực nào đó để tái sử dụng về sau, hoặc một bot tạm thời chỉ dùng riêng cho dự án này.

Dưới đây là giao diện cơ sở dữ liệu Projects trong Notion:

![Cơ sở dữ liệu Projects trong Notion](../../docs/assets/images/how-i-run-multiple-teams-of-grok-bots__03_grok-bot-guides-how-i-run-multiple-teams-of-grok-bots-04-projects-efc1a6d9.jpg)

## Cách tôi sử dụng

Khi kênh đã được tạo, tôi trao đổi trực tiếp trong kênh cùng đội hình bot để cùng nhau xác định phạm vi các đầu việc cho dự án.

PM cũng tham gia trong kênh, nhưng chủ yếu theo dõi tiến độ và đảm bảo các cơ sở dữ liệu luôn được cập nhật mới nhất.

Khi một bot bị kẹt hoặc cần thêm thông tin đầu vào, nó sẽ đánh dấu tác vụ của mình là *Blocked* rồi gắn thẻ gọi tôi ngay trong kênh. Thông thường các bot có thể tự hoàn thành rất nhiều việc, và tôi chỉ việc ngồi xem các thẻ công việc tự động di chuyển qua các cột. Thành thật mà nói, cảm giác khá là đã.

![Các thẻ công việc di chuyển qua các cột trên bảng](../../docs/assets/images/how-i-run-multiple-teams-of-grok-bots__04_grok-bot-guides-how-i-run-multiple-teams-of-grok-bots-05-tasks-f231942a.png)

Điều thú vị là càng xây dựng thêm trên mô hình này, nó lại càng giống một hệ thống vốn được thiết kế cho con người. Một bảng công việc, một người quản lý, các chuyên gia tự nhận đầu việc, một cột bị chặn (blocked) và một kênh trao đổi chung.

Đó là kết quả thử nghiệm cho đến lúc này. Nếu bạn cũng đang vận hành một đội ngũ bot, tôi rất muốn xem cách bạn tổ chức. Bạn vận hành đội hình của mình như thế nào?
