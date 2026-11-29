# Grok Bot 101

> Grok Bot là một tác tử sở hữu máy tính riêng. Tìm hiểu cách thiết lập một bot, kết nối các bot chuyên trách theo chuỗi và vận hành những quy trình làm việc tôi đang dùng hằng ngày.

- **Chuyên mục:** Bắt đầu nhanh
- **Ngày đăng:** 11/09/2026
- **Tác giả:** Matt Palmer
- **Nguồn gốc:** https://x.ai/bot/guides/grok-bot-101
- **Bản chuyển ngữ tiếng Việt:** [Lê Ẩn](../CREDITS.md)

---

![Bắt đầu với Grok Bot](../../docs/assets/images/grok-bot-101__01_grok-bot-guides-grok-bot-101-hero-7d861d71.jpg)

Grok Bot là một tác tử sở hữu máy tính riêng.

Dùng Grok Bot cho cảm giác như đang nhắn tin với một đồng nghiệp, chỉ khác là người đồng nghiệp đó có một máy tính thực thụ và luôn duy trì trạng thái. Nó có thể làm những gì bạn làm: sử dụng ứng dụng, duyệt web, viết và chạy code.

Tôi làm DevRel tại SpaceXSI. Phần lớn thời gian trong ngày của tôi là viết code, sáng tạo nội dung hoặc làm các công việc tri thức quen thuộc: truyền đạt thông tin, sắp xếp và lập kế hoạch. Trước đây tôi thường tự viết các script dùng một lần, xây dựng phần mềm bằng các tác tử lập trình, hoặc chắp vá các quy trình làm việc lại với nhau. Giờ đây tôi giao việc đó cho một bot. Thiết lập một bot chỉ mất 10 hoặc 15 phút. Sau đó tôi có thể tinh chỉnh, tái sử dụng và để nó tự chạy ngay cả khi tôi đã gập laptop.

Tôi có quay lại một [video hướng dẫn](https://x.com/mattyp/status/2092286281266962681) nếu bạn muốn xem cách tôi thiết lập các bot này.

## Grok Bot là gì?

Grok Bot là một trợ lý cá nhân có thể thực hiện mọi thao tác trên máy tính.

Chiếc máy tính này chạy trên đám mây. Nó có giao diện desktop, hệ thống tệp, terminal và các ứng dụng. Nếu tôi nhấp vào cửa sổ của bot, tôi có thể sử dụng máy tính đó giống như điều khiển máy tính từ xa. Bot có đầy đủ quyền truy cập như tôi.

![Máy tính đám mây của Grok Bot](../../docs/assets/images/grok-bot-101__02_grok-bot-guides-grok-bot-101-cloud-computer-b57bf80b.jpg)

Vì có một máy tính thực thụ, tôi có thể dạy bot một quy trình làm việc bằng cách quay lại thao tác hoặc viết một prompt. Tôi đã yêu cầu nó xem trên Costco và Amazon, thêm đồ vào giỏ hàng, rồi so sánh giá, phí giao hàng và thời gian giao.

Khi một luồng công việc cần đến tôi, bot có thể trả lại quyền điều khiển màn hình desktop cho tôi giống như một máy tính từ xa. Tôi tự điền CAPTCHA hoặc xác thực đăng nhập 2FA. Nó cũng có thể gửi cho tôi một biểu mẫu bảo mật để nhập mật khẩu hoặc API key.

Bot cũng chạy trên đám mây, nên tôi truy cập cùng một chiếc máy tính đó từ cả điện thoại lẫn máy tính bàn. Bot Marketplace của tôi có thể tìm kiếm cây *Monstera Albo lá cẩm thạch* trên Facebook vì tài khoản Facebook đã được đăng nhập sẵn trên máy.

## Cấu trúc của một bot

Tôi thường bắt đầu bằng một đoạn ghi âm giọng nói. Một bot về bản chất là tập hợp các chỉ dẫn, nên bạn có thể định nghĩa nó theo đúng cách bạn suy nghĩ.

Ở phía sau, phần cài đặt gồm ba trường thông tin:

```text
Name: Tech Demos
Title: Chuyên viên săn công nghệ hằng ngày trên X
Description: Mỗi ngày trong tuần xem qua mục dấu trang (bookmarks) của tôi, chọn một công nghệ đáng để làm bản demo, soạn thảo một prompt theo phong cách của tôi, chờ phê duyệt hoặc từ chối, sau đó kích hoạt một tác tử đám mây Cursor.
```

Bạn có thể thiết lập các mục này ngay trong khung chat hoặc trong phần Settings ở góc trên bên phải.

Hãy mô tả càng cụ thể càng tốt. Diễn giải quy trình làm việc chính xác như cách bạn tự làm, hoặc quay lại thao tác mẫu trên màn hình. Và hãy mặc định rằng bot có thể làm được những việc khó mà AI thông thường không làm nổi.

![Cấu trúc của một bot, Grocery](../../docs/assets/images/grok-bot-101__03_grok-bot-guides-grok-bot-101-anatomy-2135357a.jpg)

Tôi gọi Tech Demos là bot *DevRel* của mình.

Mỗi ngày trong tuần, nó rà soát mục bookmarks trên X của tôi để tìm công nghệ mới, soạn thảo một prompt để làm nguyên mẫu, rồi hỏi ý kiến phê duyệt của tôi.

Tôi chỉnh lại prompt một chút, bấm phê duyệt, và bot sẽ khởi chạy một Cloud Agent thông qua kết nối Cursor. Tôi có thể mở bản dựng (build) ngay lập tức trong Cursor.

Khi xong việc, bot gửi lại ảnh chụp màn hình hoặc một đoạn video ngắn và mở một PR.

![Cài đặt bot](../../docs/assets/images/grok-bot-101__04_grok-bot-guides-grok-bot-101-settings-211dc21a.jpg)

Grok Bot hỗ trợ các MCP server, plugin và skill tương tự như Cursor. Tôi đã kết nối Gmail, Google Calendar, Google Drive cùng nhiều công cụ khác. Bạn có thể kết nối nhiều tài khoản cho mỗi dịch vụ, nhờ vậy tôi có thể tra cứu cả email cá nhân lẫn email công việc, hoặc kiểm tra nhiều workspace Slack cùng lúc.

Nếu bạn đang băn khoăn liệu bot có làm được việc gì đó không, cứ hỏi thẳng nó.

## Sử dụng Grok Bot

Có ba cách để giao tiếp với một bot.

1. **Chat:** Nhắn trực tiếp cho bot.
2. **Routine (tác vụ định kỳ) và trình kích hoạt:** Một bot có thể tự đặt lịch chạy hoặc lắng nghe sự kiện từ các ứng dụng khác. Nó có thể theo dõi một luồng trao đổi trên Slack hoặc một GitHub PR.
3. **Các bot khác:** Các bot có thể nhắn tin cho nhau và kích hoạt lẫn nhau.

![Routine (tác vụ định kỳ) và trình kích hoạt](../../docs/assets/images/grok-bot-101__05_grok-bot-guides-grok-bot-101-routines-3ee4464a.jpg)

## Phân quyền và máy tính dùng chung

Nếu bạn đăng nhập vào Amazon trên chiếc máy tính mà tác tử có quyền sử dụng, về mặt kỹ thuật nó có thể mua bất cứ thứ gì nó muốn, giống hệt như một con người.

Các bot được kiểm soát bằng phân quyền, một tác tử kiểm duyệt và danh sách cho phép/chặn. Bạn viết các quy tắc bằng ngôn ngữ tự nhiên trong Settings > General > Agent. Một tác tử kiểm duyệt độc lập sẽ rà soát các hành động được đề xuất và có thể cho phép, chặn hoặc chuyển lên cho bạn quyết định. Danh sách cho phép và chặn giúp định hướng tác tử kiểm duyệt đó. Bạn đang tin tưởng mô hình sẽ tuân theo những gì bạn đã viết. Toàn bộ công việc vẫn diễn ra trong một môi trường cô lập.

Phần lớn chúng ta đã quen với việc định nghĩa quy tắc cho tác tử bằng code hoặc JSON. Với Grok Bot, các quy tắc chính là một prompt.

![Quy tắc cho phép và từ chối](../../docs/assets/images/grok-bot-101__06_grok-bot-guides-grok-bot-101-permissions-e0c14511.jpg)

Một lưu ý nữa: nếu bạn đăng nhập vào một trang web bằng một bot, mọi bot khác cũng có thể truy cập trang web đó.

## Chuỗi phối hợp nhiều bot

Tôi xem các bot như những chuyên gia. Vì chúng có thể trò chuyện với nhau, một chuyên gia có thể nhờ một chuyên gia khác hỗ trợ.

Bạn có thể đưa nhiều bot vào cùng một nhóm chat. Một routine (tác vụ định kỳ) hằng ngày có thể luân chuyển một yêu cầu qua nhiều bot khác nhau cho đến khi công việc hoàn tất.

Bot Marketplace của tôi theo dõi Facebook Marketplace và Craigslist để săn máy pha cà phê espresso.

Khi cần đưa ra quyết định cân nhắc, nó có thể hỏi ý kiến bot Chánh văn phòng của tôi.

![Bot Marketplace trong chuỗi phối hợp bot](../../docs/assets/images/grok-bot-101__07_grok-bot-guides-grok-bot-101-chain-8599ce17.jpg)

## Bốn quy trình bot tôi cực kỳ tâm đắc

**CRM cá nhân**

Tôi dựng quy trình này trên điện thoại chỉ trong 10 đến 15 phút.

Prompt sử dụng: biến danh sách những người tôi đang theo dõi trên X thành một CRM cá nhân riêng tư trong Notion, chỉ sử dụng thông tin hồ sơ công khai.

Tôi theo dõi khoảng 800 đến 900 người. Bảng dữ liệu có ảnh đại diện, phần mô tả và đường dẫn trỏ về từng trang cá nhân công khai.

Mỗi khi đi công tác, tôi có thể dùng nó để kết nối lại với những người mình đã quen và rủ họ đi uống cà phê.

Tôi đúng kiểu anh chàng hay rủ đi cà phê phiền phức đấy.

Bất cứ việc gì tôi phải làm thủ công trên LinkedIn hay X, tôi đều giao cho bot. Bất cứ việc gì mà tôi thấy ngại khi nhờ thực tập sinh làm, tôi cũng giao cho bot.

![Danh sách người theo dõi trên X trong Notion](../../docs/assets/images/grok-bot-101__08_grok-bot-guides-grok-bot-101-crm-96fc9a9f.jpg)

**Arnold, bot huấn luyện thể hình của tôi**

Trước đó tôi đã tự vibe-code một ứng dụng tập sức mạnh. Nó tốn hàng tuần trời công sức. Tuy hữu ích nhưng mất nhiều thời gian bảo trì và vẫn thường xuyên gặp lỗi. Một ngày nọ tôi tự hỏi: “nếu thứ này là một bot thì sao?”

Tôi chuyển toàn bộ nó vào khung chat.

**Arnold** là huấn luyện viên lập trình giáo án tập sức mạnh và tăng cơ của tôi. Tôi tách ứng dụng cũ thành các MCP server, skill và plugin chỉ bằng cách trò chuyện với Grok.

Grok Bot đã tự xây dựng hạ tầng đó từ... ngay bên trong Grok Bot.

Chức năng cốt lõi vẫn giữ nguyên, nhưng kết quả cuối cùng gọn nhẹ hơn hẳn: ít phải bảo trì hơn, ít lỗi hơn và không còn đau đầu nữa.

Vòng lặp phản hồi cũng nhanh hơn ứng dụng cũ. Giờ đây việc cập nhật logic hay hành vi chỉ đơn giản là nhắn tin với bot: dùng chung một giao diện với chính việc sử dụng ứng dụng.

Nếu bạn có thể tách một ứng dụng thành đầu vào, logic xử lý và kho lưu trữ dữ liệu, rất có thể bạn sẽ biến nó thành một bot được. Biết đâu bạn sẽ thấy đó là giải pháp tốt hơn hẳn phần mềm vibe-code.

![Arnold, phần mềm huấn luyện cá nhân ngay trong khung chat](../../docs/assets/images/grok-bot-101__09_grok-bot-guides-grok-bot-101-arnold-51588c2d.jpg)

**Viết code cùng Grok Bot**

Tác tử vòng lặp bên ngoài (outer loop) của tôi thu thập ngữ cảnh từ Slack, Notion, GitHub và tài liệu, sau đó chuyển một prompt sạch sẽ sang cho tác tử đám mây Cursor để chạy vòng lặp bên trong trực tiếp xây dựng phần mềm.

Nếu bạn bắt một tác tử vừa đọc tệp, vừa bàn luận xem nên làm gì, rồi lại giao luôn việc sửa lỗi ngay trong cùng phiên đó, tác tử ấy sẽ mang theo hàng đống ngữ cảnh nhiễu.

Dùng một tác tử ở “vòng lặp bên ngoài (outer loop)” là cách giữ cho ngữ cảnh nhiễu không lọt vào các bộ thực thi “vòng lặp bên trong” trực tiếp làm việc.

Bot của tôi am hiểu tường tận codebase của Cursor, tài liệu hướng dẫn và các repo marketing. Nó viết prompt bằng các skill Cursor của tôi, bao gồm cả plugin **pstack** của Lauren.

Một điểm phân biệt quan trọng: Grok Bot không tự viết code. Nó tạo ra đúng những prompt mà *chính tôi sẽ viết*, rồi gửi chúng tới một bộ khung lập trình chuyên biệt nằm trong Cursor.

![Vòng lặp bên ngoài (outer loop) đẩy sang Cursor](../../docs/assets/images/grok-bot-101__10_grok-bot-guides-grok-bot-101-outer-loop-8d01a411.jpg)

**Tìm kiếm xuyên suốt Slack, Notion, GitHub**

Nếu công ty bạn dùng Notion, Slack và một hệ thống wiki, việc vừa trả lời email vừa tìm kiếm thông tin rất vất vả.

Tôi dùng **Cursor Product Expert** để hỏi các câu hỏi về sản phẩm và cách công ty vận hành.

Tôi thường xuyên hỏi Grok Bot xem chính Grok Bot hoạt động như thế nào. Nó đọc codebase, kiểm tra các cuộc thảo luận trên Slack, quét tài liệu thiết kế trong Notion rồi trả lời cho tôi.

Giờ đây tôi hỏi Grok Bot còn nhiều hơn hỏi đồng nghiệp! Cảm giác rất tuyệt vì tôi có thể tôn trọng thời gian của họ và giảm tình trạng quá tải vì Slack.

![Tìm kiếm xuyên suốt Slack, Notion, GitHub](../../docs/assets/images/grok-bot-101__11_grok-bot-guides-grok-bot-101-search-e4c7ad20.jpg)

### Tiếp theo sẽ là gì

Grok Bot là một tác tử có sẵn máy tính trên đám mây. Nó có thể viết và chạy code, vận hành phần mềm, thực hiện các quy trình làm việc và điều khiển máy tính giống hệt như tôi.

Điểm khác biệt chính so với nhiều tác tử cá nhân khác là không cần thiết lập phức tạp. Càng ngày tôi càng có thể tái tạo một quy trình làm việc chỉ bằng cách yêu cầu Grok Bot thực hiện.

Vậy nên điều tôi tạo ra không bị giới hạn bởi khả năng của Grok Bot, mà bởi trí tưởng tượng của chính tôi về những việc có thể giao cho nó. Hãy thử xem nhé. Tôi rất háo hức chờ xem bạn sẽ xây dựng được gì.
