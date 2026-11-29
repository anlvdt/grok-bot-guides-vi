# Grok Bot dành cho GTM

> Cách tôi sử dụng Grok Bot cho mảng Enterprise GTM tại SpaceXSI: bot Chánh văn phòng, các prompt tìm kiếm khách hàng và theo dõi tài khoản, cập nhật slide trực tiếp, cùng phần còn lại của đội ngũ.

- **Chuyên mục:** Kinh doanh
- **Ngày đăng:** 16/08/2026
- **Tác giả:** Krista Letz
- **Nguồn gốc:** https://x.ai/bot/guides/grok-bot-for-gtm
- **Bản chuyển ngữ tiếng Việt:** [Lê Ẩn](../CREDITS.md)

---

Đây là cách tôi sử dụng Grok Bot cho mảng Enterprise GTM tại SpaceXSI.

Khi mới bắt đầu dùng thử nội bộ chính sản phẩm này (dogfooding), Grok Bot nhanh chóng được đón nhận rộng rãi khắp công ty, và tôi đã tạo một tài liệu Notion nội bộ về cách mình dùng Grok Bot để chia sẻ với đội ngũ. Tôi muốn công khai tài liệu này ra bên ngoài phòng khi hữu ích cho các tổ chức GTM khác đang thiết lập Grok Bot.

Grok Bot mang lại cảm giác khác biệt với tôi vì nó không chỉ là một cộng sự cùng suy nghĩ, mà tôi còn có thể tin tưởng giao cho nó tự đi thực thi trọn vẹn công việc từ đầu đến cuối. Mỗi tuần nó lại học thêm về cách tôi làm việc và ngày càng sắc bén hơn.

## Mẹo để bắt đầu

Hãy đảm bảo Grok Bot được kết nối với những công cụ bạn dùng hằng ngày, ví dụ: Salesforce, Gmail, Calendar, Sheets, Drive, Slack, Notion, Granola để ghi chú cuộc họp, Figma cho slide thuyết trình, X, LinkedIn, kho dữ liệu của bạn và nhiều công cụ khác.

![Grok Bot có máy tính riêng](../../docs/assets/images/grok-bot-for-gtm__01_grok-bot-guides-grok-bot-for-gtm-02-computer-9eeacee3.jpg)

Bot có máy tính riêng chạy 24/7 nên bạn vẫn hoàn thành được công việc ngay cả khi đã gập laptop.

Các con bot của bạn có bộ nhớ nên sẽ ghi nhớ sở thích của bạn và học văn phong viết của bạn. Hãy yêu cầu bot quét qua Gmail và Slack để học cách bạn viết.

Một trong những cách dùng bot yêu thích nhất của tôi là thông qua [ứng dụng di động](https://docs.x.ai/grok-bot/mobile) và nhập liệu bằng giọng nói, nhờ vậy tôi có thể giao việc cho bot ngay cả khi không ngồi trước máy tính. Điều này khiến việc dựng slide hay kéo thông tin từ các công cụ trở nên cực kỳ tiện lợi những lúc không có laptop bên cạnh.

## Tự vận hành đội ngũ bot của riêng bạn

**Bot Chánh văn phòng**

Bot Chánh văn phòng của tôi phụ trách chuẩn bị tài liệu họp, xử lý hộp thư đến, soạn nháp thư phản hồi sau cuộc gọi và điều phối phần còn lại của đội ngũ. Bạn có thể bảo bot Chánh văn phòng khởi tạo các tác tử khác và sắp xếp các con bot của mình thành từng mục. Tôi thích ghim (pin) Bot Chánh văn phòng lên đầu vì đây là con bot tôi dùng thường xuyên nhất.

**Chuẩn bị họp hằng ngày**

Hãy bảo bot tạo một routine (tác vụ định kỳ) để chuẩn bị cho các cuộc họp trong ngày của bạn, tổng hợp dữ liệu từ các công cụ (Salesforce, Gmail, Slack, Granola, Gong, hoặc tìm kiếm trực tuyến nếu đó là một cuộc họp mới). Tôi chuộng bản tóm tắt ngắn gọn, dễ đọc lướt trên điện thoại trong lúc di chuyển đi làm. Bạn cũng có thể yêu cầu bot tạo sẵn các bộ slide tùy chỉnh trước các cuộc gọi trong ngày (nó sẽ tự gọi sang bot làm slide của tôi).

![Chuẩn bị họp hằng ngày](../../docs/assets/images/grok-bot-for-gtm__02_grok-bot-guides-grok-bot-for-gtm-05-daily-prep-06d1d107.jpg)

**Bot tìm kiếm khách hàng tiềm năng (Prospecting bot)**

Xây dựng kế hoạch tạo phễu cơ hội bán hàng (pipeline), kéo dữ liệu tín hiệu mua hàng (intent data), thực hiện nghiên cứu sâu (tự xem webinar, nghe podcast, tìm bài blog, quét LinkedIn/X để tìm các bài đăng liên quan). Cá nhân hóa thông điệp dựa trên các ưu tiên của công ty mục tiêu và điểm chạm cá nhân, soạn nháp sẵn trong Gmail, và viết nội dung theo đúng giọng văn của bạn. Tôi thích cho bot này chạy qua đêm để sáng ra là có sẵn kết quả.

**Bot chuyên gia khách hàng**

Mỗi tài khoản chiến lược có một tác tử riêng (cũng áp dụng rất tốt cho các khách hàng tiềm năng hàng đầu). Nó theo dõi các kênh Slack liên quan, tiêu hóa nội dung các cuộc gọi, email và luồng Slack, đồng thời chạy bản tin điểm tin truyền thông hằng tuần về tài khoản đó (bài đăng của lãnh đạo cấp cao trên X / LinkedIn, xem webinar, tìm podcast và bài blog). Nó cũng đánh dấu các yêu cầu tính năng phát sinh từ cuộc gọi, cập nhật cho tôi về các ticket hỗ trợ và tìm những tính năng mới phù hợp với khách hàng.

Bản tin điểm tin truyền thông hằng tuần:

```text
Bản tin điểm tin truyền thông hằng tuần cho [tài khoản khách hàng]. Trước lần chạy đầu tiên, hãy hỏi tôi xem chúng tôi bán vào ngành nào và danh mục sản phẩm gì, những chủ đề nào được tính là tín hiệu quan trọng với chúng tôi, và những vai trò hoặc phòng ban nào tại tài khoản khách hàng là quan trọng nhất (có thể là kỹ thuật, tài chính, vận hành, marketing, bất cứ ai là người ra quyết định mua). Lưu lại các câu trả lời và sử dụng chúng cho mọi lần chạy sau.

Chỉ quét tìm nội dung MỚI: tìm kiếm web các hội thảo trực tuyến (webinar), podcast và bài nói chuyện có ghi hình có sự góp mặt của nhân sự tại tài khoản khách hàng, ưu tiên các vai trò tôi đã dặn là quan trọng, cộng thêm các buổi phỏng vấn chiến lược của ban lãnh đạo. Tìm kiếm trên X các bài đăng gần đây từ hoặc về các tài khoản chính thức của công ty và những nhân sự đã biết tại đó, ưu tiên các chủ đề tín hiệu tôi đã lưu và bất kỳ đề cập nào tới danh mục sản phẩm của chúng tôi hoặc đối thủ cạnh tranh. Duy trì một tệp trạng thái lưu mọi thứ đã tổng hợp trước đó và đối chiếu để chỉ báo cáo những mục thực sự mới.

Với mỗi mục mới, hãy trực tiếp đọc/nghe/xem trọn vẹn nội dung đó. Đối với podcast và bài nói chuyện: lấy bản chép lời (transcript) hoặc ghi chú chương trình (show notes), xem video nếu có bản ghi hình, hoặc tải xuống và chuyển giọng nói thành văn bản nếu chỉ có âm thanh. Sau đó đưa cho tôi 3 đến 6 điểm rút ra chính, mọi đề cập tới danh mục của chúng tôi và đối thủ kèm sắc thái tích cực/tiêu cực, các trích dẫn đáng chú ý kèm mốc thời gian, và một dòng giải thích tại sao điều này quan trọng với tài khoản khách hàng. Đối với bài đăng trên X: tác giả, ngày đăng, nội dung văn bản, liên kết và lý do tại sao nó quan trọng. Đánh dấu bất cứ điều gì trông giống tín hiệu mua hàng hoặc phát ngôn công khai về cách họ mua sắm hay xây dựng hệ thống trong lĩnh vực của chúng tôi.

Gửi một bản tổng hợp duy nhất mỗi tuần. Nếu không có gì mới, chỉ gửi một dòng ngắn gọn báo vậy. Nếu thực sự không thể lấy được bản chép lời, hãy nói rõ và tóm tắt từ ghi chú chương trình thay vì bỏ qua mục đó. Cập nhật tệp trạng thái sau mỗi lần chạy.
```

**Tác tử phân tích dữ liệu**

Tôi kết nối tác tử này với các công cụ liên quan để theo dõi dữ liệu mức độ sử dụng trên toàn bộ tập khách hàng mình phụ trách.

**Bot chuyên gia sản phẩm**

Tôi gọi con này là "kỹ sư 10x". Một tác tử được kết nối thẳng vào codebase để trả lời những câu hỏi chuyên sâu vượt quá hiểu biết sản phẩm của tôi. Khi khách hàng hỏi một câu mang tính kỹ thuật ngay trên cuộc gọi trực tiếp, tôi hỏi tác tử này và nhận lại câu trả lời chuẩn chỉnh để phản hồi khách hàng, không cần phải đi hỏi kỹ sư hay lục tung Slack, Notion, tài liệu, v.v. Nếu bạn không có quyền truy cập repo, một công cụ tri thức nội bộ như Glean có thể thay thế làm nguồn dữ liệu.

**Tác tử họp 1:1**

Chuẩn bị cho buổi đồng bộ hằng tuần với quản lý của tôi. Tôi ghi chú các cuộc họp bằng Granola để có thể bàn giao lại các đầu việc mà quản lý và tôi đã trao đổi trong buổi 1:1 và cài đặt nhắc nhở.

**Bot dự báo doanh số (Forecasting bot)**

Kéo dữ liệu từ Granola, Gong, Slack và email, rồi tự động cập nhật ghi chú cơ hội bán hàng (opportunity) trên Salesforce. Tôi đưa cho nó đúng định dạng cập nhật mình muốn, và điều này giúp tôi tinh gọn các buổi họp rà soát dự báo doanh số cũng như đảm bảo ghi chú của mình luôn được cập nhật mới nhất.

**Bot làm slide (Slides)**

Bot làm slide của tôi quản lý các bộ tài liệu thuyết trình khách hàng trong Figma dựa trên hệ thống nhận diện thương hiệu và một bộ slide gốc (master deck) do nó duy trì. Nó nhân bản để tùy chỉnh cho từng khách hàng và thậm chí dịch bộ slide sang các ngôn ngữ khác. Hãy cung cấp sẵn bộ quy chuẩn thiết kế của bạn cho bot ngay từ đầu.

Kỹ năng yêu thích của tôi là tự động cập nhật slide ngay trong lúc tôi đang gọi điện với khách hàng, dựa trên bản chép lời của Granola. Hãy dừng ghi âm Granola khoảng 5 hoặc 10 phút trước khi cuộc gọi kết thúc rồi cho chạy trực tiếp ngay lúc đó, để bạn khép lại buổi họp bằng một trang slide được dựng từ chính những gì khách hàng vừa chia sẻ trong phần khai thác nhu cầu (Discovery), hoặc dùng nó làm tài liệu gửi sau cuộc họp hay mở đầu cho buổi trao đổi kế tiếp.

**Bot huấn luyện viên kinh doanh (Sales Coach)**

Cho bot xem lại các cuộc gọi với khách hàng bên ngoài của bạn trên Gong, và góp ý cho bạn biết điểm nào có thể cải thiện hoặc điểm nào bạn đã làm tốt.

## Các mẹo và kỹ năng hữu ích

- Cho Grok Bot làm quen ban đầu (onboarding) như một đồng đội mới. Lần đầu tiên cùng làm một tác vụ, tôi yêu cầu tác tử bật ghi lại, tự mình tiếp quản máy tính để thao tác mẫu, rồi bảo nó biến đoạn ghi hình đó thành một kỹ năng (skill). Ví dụ: tôi đã chỉ cho bot cách mình thích nghiên cứu các bên liên quan trên X.
- Nạp cho nó bài viết của bạn. Bảo nó quét hộp thư đã gửi và xây dựng hồ sơ văn phong trước khi soạn thảo bất cứ thứ gì. Hãy đưa cho bot vài mẫu email tiếp cận khách hàng mà bạn tâm đắc nhất.
- Phản hồi cho bot và tạo quy tắc cho những đầu ra bạn không thích. Tôi tạo ra các kỹ năng (ví dụ: tôi có một kỹ năng chống văn phong sáo rỗng - anti-slop) và các quy tắc liên tục được chỉnh sửa theo thời gian; mỗi lần nắn chỉnh tác tử, tôi lại bảo nó bổ sung vào kỹ năng của mình.
- Bot của bạn có thể chạy song song nhiều việc; hãy bảo bot khởi chạy nhiều tác tử đám mây (cloud agents) cho các tác vụ song song, và đóng gói việc này thành một kỹ năng.
- Hãy nhờ bot Chánh văn phòng rà soát toàn bộ các con bot và tác vụ của bạn xem có chỗ nào tự động hóa thêm, chạy song song hoặc sắp xếp gọn gàng hơn được nữa không. Bạn cũng có thể yêu cầu nó dọn dẹp các routine (tác vụ định kỳ) không còn cần thiết.
- Bạn có thể đưa nhiều bot vào cùng một nhóm chat để phối hợp xử lý một đầu việc, và các con bot của bạn có thể tự gọi sang những tác tử chuyên biệt khác (ví dụ: để tạo slide, bot Chánh văn phòng của tôi thường tự gọi bot làm slide).

Mỗi tuần tôi đều tinh chỉnh thêm cách dùng Grok Bot; đây là công cụ AI đầu tiên mang lại cảm giác như một người đồng nghiệp đáng tin cậy, và tôi không phải liên tục viết lại đầu ra hay trông chừng từng bước của tác tử. Phần lớn thời gian ban ngày của tôi dành cho các cuộc gọi với khách hàng, nên trước đây buổi tối tôi thường phải mất hàng giờ ngồi làm bù các việc hành chính. Giờ đây tôi có thể chuyển phần lớn khối lượng đó cho các con bot và dành nhiều thời gian hơn tiếp xúc trực tiếp với khách hàng.

Bạn có thể [dùng thử Grok Bot tại đây](https://x.ai/bot) và cho tôi biết cảm nhận của bạn nhé!
