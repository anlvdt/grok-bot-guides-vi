# Grok Bot cho bán hàng do nhà sáng lập dẫn dắt

> Cách bán hàng ở vai trò nhà sáng lập với Grok Bot: nghiên cứu ICP, tiếp cận đối tác đồng thiết kế (design partner), chuẩn bị cuộc gọi, xây dựng cẩm nang thực chiến cho khách hàng đầu tiên và dự báo pipeline.

- **Chuyên mục:** Kinh doanh
- **Ngày đăng:** 06/10/2026
- **Tác giả:** Simon Lackowski
- **Nguồn gốc:** https://x.ai/bot/guides/grok-bot-for-founder-led-sales
- **Bản chuyển ngữ tiếng Việt:** [Lê Ẩn](../CREDITS.md)

---

![Grok Bot cho bán hàng do nhà sáng lập dẫn dắt](../../docs/assets/images/grok-bot-for-founder-led-sales__01_grok_bot_for_founderled_sales-d939c4a2.png)

Tôi là Simon Lackowski và tôi làm việc trực tiếp với các nhà sáng lập trong chương trình Grok for Startups, tư vấn cho họ về những vấn đề cấp bách nhất, như tìm kiếm khách hàng giai đoạn đầu và hoàn thiện sản phẩm theo phản hồi từ họ.

Là một trong những SDR đầu tiên tại Cursor, tôi đã trải nghiệm thực tế việc mọi vai trò GTM giao thoa cùng lúc, đặc biệt trong giai đoạn tăng trưởng nóng và thử nghiệm liên tục: từ nghiên cứu thị trường, SDR, AE cho đến RevOps. Tôi tự tìm tài khoản mục tiêu, viết email, chuẩn bị cuộc gọi cho các AE, gửi thư theo dõi sau cuộc gọi và hỗ trợ theo dõi dự báo doanh thu.

Không có đầu việc nào trong số đó là bất khả thi khi làm riêng lẻ. Nhưng từng việc lại cạnh tranh trực tiếp với thời gian xây dựng sản phẩm và trò chuyện cùng khách hàng — hai việc mà các nhà sáng lập cần dồn phần lớn thời gian và sự tập trung.

Tôi đã xây dựng bộ gói Grok Bot cho hoạt động bán hàng do nhà sáng lập dẫn dắt mang tên Founder Mode, nhằm xử lý toàn bộ công việc bán hàng cho startup giai đoạn đầu: gồm một bot Chánh văn phòng và 8 bot chuyên trách. Những Grok Bot này làm việc xuyên đêm, ghi nhớ cách bạn bán hàng và chủ động giúp tạo ra doanh thu ngay trong đêm.

Các bot sẽ nghiên cứu, soạn nháp và chuẩn bị sẵn mọi thứ, giúp bạn mở rộng quy mô mà không làm giảm chất lượng tương tác với khách hàng tiềm năng và khách hàng hiện hữu.

## Bắt đầu nhanh

Bước một là cài đặt [gói thiết lập Founder Mode](https://x.ai/bot/rgNU5t4jZko9RM8u2W17C): gồm một bot Chánh văn phòng, 4 thư mục thanh bên (Pipeline, Customers, Product, Marketing), 8 bot, 16 routine (tác vụ định kỳ) đang tạm dừng và một thư mục dữ liệu dùng chung. Quá trình làm quen ban đầu (onboarding) sẽ hỏi khoảng 20 câu hỏi: về công ty, bài giới thiệu sản phẩm, mẫu giọng văn, ICP, danh sách tài khoản mục tiêu, đối thủ cạnh tranh, định nghĩa mức độ ưu tiên P0, các trình kết nối và những routine nào cần bật. Mọi routine đều giữ trạng thái tạm dừng cho đến khi bạn xác nhận lịch chạy mong muốn.

Tiếp theo, hãy kết nối các công cụ bạn đang dùng. Với tôi đó là Gmail và Calendar (chỉ quyền đọc và soạn nháp), một tệp CSV theo dõi giao dịch cho đến khi quy mô vượt ngưỡng cần CRM chuyên dụng, LinkedIn và X (chỉ quyền đọc và soạn nháp, tôi tự đăng thủ công), cùng Granola để lưu ghi chú cuộc gọi. Các tùy chọn mở rộng sau này gồm: HubSpot hoặc Attio, GitHub cho Product Bot, Stripe hoặc Mercury để kiểm tra dòng tiền, và Zapier hoặc Make cho các webhook thời gian thực.

Grok Bot chạy trên máy tính đám mây riêng, nên vẫn tiếp tục làm việc ngay cả khi bạn đã gập laptop. Nhờ vậy, sáng hôm sau khi tôi đến văn phòng, Grok Bot đã chuẩn bị sẵn toàn bộ các đầu việc tôi cần xử lý.

Rất may là các bot đều có bộ nhớ. Khi thiết lập Outreach Bot, tôi cho bot đọc email của mình để nắm bắt phong cách tiếp cận hiệu quả nhất với tôi. Founder Mode đã viết lại tài liệu hướng dẫn giọng văn từ các ví dụ đó và yêu cầu các bot soạn thảo đọc lại mỗi lần viết. Bạn cũng có thể thiết lập tiêu chuẩn thế nào là "đạt chất lượng" theo cách tương tự.

## Hành trình bán hàng do nhà sáng lập dẫn dắt

Grok Bot ánh xạ trực tiếp vào từng bước mà các nhà sáng lập phải đi qua trước khi tuyển nhân sự kinh doanh đầu tiên:

1. **Xác định ICP:** Ai thực sự nhận được giá trị từ sản phẩm, họ đang ở đâu, và ai là người quyết định chi trả (economic buyer) so với người trực tiếp gặp nỗi đau.
2. **Tìm đối tác đồng thiết kế (design partner):** Chuyển hóa ICP thành danh sách mục tiêu ngắn gọn và tìm đường kết nối ấm để tiếp cận.
3. **Chuẩn bị cho các buổi gặp đầu tiên:** Nghiên cứu tài khoản, tập dượt kịch bản và lên kế hoạch khai thác nhu cầu (discovery).
4. **Xây dựng cẩm nang thực chiến đầu tiên:** Biến những cuộc gọi ban đầu thành quy trình có thể lặp lại và sẵn sàng bàn giao về sau.
5. **Vận hành pipeline và dự báo:** Giữ các giao dịch luôn tiến triển và nhận diện yếu tố nào thực sự tạo ra doanh thu.
6. **Cải thiện sản phẩm tốt hơn:** Dùng phản hồi từ khách hàng và phản hồi về sản phẩm thu thập được để sắp xếp mức độ ưu tiên cho tính năng mới.

## Mỗi bot một nhiệm vụ chuyên biệt

Mỗi bot phụ trách một công việc riêng và nằm trong một thư mục được đánh dấu màu sắc rõ ràng, nhờ đó tôi có thể nhìn bao quát cách các bộ phận trong đội ngũ bot phối hợp với nhau. Tôi thiết kế gói này để mô phỏng trải nghiệm làm nhà sáng lập ở giai đoạn đầu. Dưới đây là chi tiết cách tôi thiết lập:

**Founder Mode** là bot duy nhất tôi trao đổi hằng ngày. Lúc 8 giờ sáng, bot gộp các routine và quy trình tự động hóa của mọi Grok Bot khác thành một danh sách hành động trong ngày. Thứ Sáu hằng tuần, bot chạy bản tổng hợp pipeline và thắng/thua (win/loss). Thứ Hai hằng tuần, bot đối chiếu với doanh thu thực thu. Mỗi tháng một lần, bot soạn nháp báo cáo cập nhật nhà đầu tư và đề xuất làm mới ICP. Các tin nhắn khách hàng mức P0 sẽ đổ thẳng về đây ngay lập tức.

**Sell Bot** (Pipeline) xử lý các cuộc trao đổi trực tiếp. Trước cuộc gọi, bot tạo bản tóm tắt chuẩn bị từ lịch họp, ghi chú Granola và sơ đồ các bên liên quan. Sau cuộc gọi, bot soạn nháp bản tóm tắt nội dung, email theo dõi và đề xuất cập nhật giai đoạn giao dịch. Đề xuất báo giá, định giá và hợp đồng luôn cần tôi phê duyệt.

**Outreach Bot** (Pipeline) chuẩn bị sẵn lô tiếp cận chủ động (outbound) hằng ngày lúc 7 giờ sáng: gồm email lạnh, chuỗi theo dõi cách nhau 5 đến 6 ngày và tự dừng sau khoảng 8 điểm chạm, cùng tin nhắn LinkedIn — tất cả được ghép thành từng cặp đồng bộ cho mỗi khách hàng tiềm năng. Bot đọc tệp theo dõi giao dịch trước tiên và bỏ qua bất kỳ ai đang có giao dịch hoạt động hoặc bị gắn nhãn không liên hệ. Khách hàng tiềm năng ấm (warm lead) được chuyển sang từ Social Bot. Toàn bộ lô tin nhắn đều chờ tôi phê duyệt.

**Inbox Bot** (Customers) kiểm tra email hỗ trợ hai lần mỗi ngày. Bot gắn thẻ từng mục, xếp hạng từ P0 đến P4, soạn nháp phản hồi theo đúng giọng văn của tôi và ghi toàn bộ vào nhật ký phản hồi dùng chung. Bot phân biệt đâu là lời khen xã giao và đâu là hành vi thực tế trong quá khứ (áp dụng tư duy từ "The Mom Test"). Các sự cố và lỗi P0 được báo thẳng lên Founder Mode ngay lập tức. Khi một bản phát hành mới ra mắt, bot soạn nháp thông báo gửi lại cho tất cả những người từng yêu cầu đúng tính năng đó.

**Insights Bot** (Customers) gom nhóm nhật ký phản hồi, tín hiệu thị trường và tóm tắt cuộc gọi mỗi tuần một lần. Bot xếp hạng các chủ đề theo tần suất xuất hiện, số lượng tài khoản và giá trị pipeline bị ảnh hưởng, đồng thời đề xuất điều chỉnh ICP. Chủ đề đứng đầu chỉ được chuyển sang Product Bot khi vượt qua ngưỡng mà tôi đã đặt ra.

**Product Bot** (Product) biến chủ đề xếp hạng cao thành một bản đặc tả ngắn (spec), một issue trên GitHub và một pull request nháp do tác tử đám mây mở sẵn. Bot không bao giờ tự merge. Sau khi được merge, bot soạn nháp ghi chú phát hành (release notes) và chuyển cho Inbox Bot để khép kín vòng phản hồi với khách hàng.

**Stalk Bot** (Product) theo dõi đối thủ cạnh tranh bằng email nghiên cứu riêng của bot, tuyệt đối không dùng email cá nhân của tôi. Mỗi lần quét đều báo cáo những điểm mới thay đổi và kết lại bằng một nước đi định vị đối trọng cho Sell Bot cùng một góc khai thác nội dung cho Content Bot. Bot không bao giờ tự đăng bài hay liên hệ với bất kỳ ai.

**Content Bot** (Marketing) soạn nháp bài đăng LinkedIn và X theo giọng văn của tôi, các nghiên cứu tình huống (case study) ẩn danh, thông báo ra mắt và lịch nội dung hằng tuần. Bot cung cấp ngược các luận điểm chứng minh cho Sell Bot và Outreach Bot. Tôi tự tay đăng toàn bộ bài viết.

**Social Bot** (Marketing) quét xu hướng vào mỗi sáng trong tuần, theo dõi các kênh mạng xã hội của tôi và các tài khoản mục tiêu, soạn nháp phản hồi, đồng thời chuyển bất kỳ ai có tương tác sang Outreach Bot dưới dạng khách hàng tiềm năng ấm.

## Cách các bot bàn giao công việc cho nhau

Insights Bot xem xét những gì khách hàng đang nói về sản phẩm của bạn trong các cuộc gọi gần đây, những tính năng nào người dùng tích cực (power user) đang khai thác nhiều nhất, đồng thời phân tích hồ sơ khách hàng để hiểu ICP đã dịch chuyển ra sao và gợi ý danh sách người dùng nên xin phản hồi.

Cùng lúc đó, Social Bot quét tìm những khách hàng tiềm năng đang đăng bài trên X về đúng nỗi đau mà doanh nghiệp bạn giải quyết. Insights Bot và Social Bot chuyển các khách hàng tiềm năng ấm này sang Outreach Bot. Một phản hồi từ họ sẽ trở thành bản chuẩn bị cuộc gọi và bản tóm tắt của Sell Bot. Phản hồi sản phẩm đi vào Inbox Bot, rồi qua Insights Bot. Khi một chủ đề đủ rõ ràng, Product Bot lên đặc tả và triển khai. Inbox Bot đóng vòng phản hồi với người dùng. Content Bot kể lại câu chuyện đó. Founder Mode gom toàn bộ vào một danh sách việc hằng ngày.

## Một tuần làm việc cùng Grok Bot

Sáng thứ Hai, Founder Mode đăng danh sách hành động trong ngày. Trong đêm, Social Bot đã quét xong xu hướng và Outreach Bot đã chuẩn bị sẵn 8 cặp email kèm tin nhắn LinkedIn. Mọi khách hàng tiềm năng đều được phân loại vào 3 nhóm:

- **KEEP (Giữ lại):** Phù hợp cao với ICP, có tín hiệu thực tế và có đường tiếp cận. Bản nháp đã chuẩn bị sẵn.
- **HOLD (Tạm giữ):** Phù hợp tốt, nhưng vẫn thiếu một yếu tố nào đó, chẳng hạn như tín hiệu rõ ràng cho câu hỏi "tại sao lại là lúc này".
- **DQ / skip (Loại / bỏ qua):** Đã có giao dịch đang chạy, đã là khách hàng, hoặc bị đánh dấu không liên hệ. Outreach Bot không bao giờ soạn nháp gửi cho nhóm này.

Đến giữa tuần, Sell Bot đã có sẵn bản chuẩn bị từ tối hôm trước cho mỗi cuộc gọi, còn bản tóm tắt và thư theo dõi nằm gọn trong mục Thư nháp chỉ vài phút sau khi cuộc gọi kết thúc. Inbox Bot đã soạn sẵn phản hồi về bảo mật trong đó đánh dấu rõ mọi tuyên bố chưa được xác minh. Kết thúc tuần vào thứ Sáu là bảng xếp hạng của Insights Bot và bản tổng hợp pipeline của Founder Mode: các chủ đề được xếp hạng theo số tài khoản và giá trị pipeline bị ảnh hưởng, các bước tiếp theo bị đình trệ được gắn cờ, kèm theo danh sách ngắn các cam kết cho tuần tới. Không có bất kỳ nội dung nào được gửi đi khi chưa có sự đồng ý của tôi.

## Một prompt để sao chép dùng ngay

Đây là prompt quét tìm đối tác đồng thiết kế mà tôi chạy qua Founder Mode vào mỗi thứ Hai. Hãy dán vào và điền nội dung trong dấu ngoặc vuông cho hệ thống Grok Bot của riêng bạn.

Trong gói Founder Mode, Outreach Bot và Insights Bot đã đảm nhiệm sẵn phần lớn công việc này ngay khi bạn bật các routine lên.

```text
Vào 7 giờ sáng thứ Hai hằng tuần theo múi giờ của tôi, hãy tìm các công ty khớp với ICP của tôi và vừa đăng bài về [vấn đề] hoặc tuyển dụng cho [vị trí] trong tuần này.

Trước lần chạy đầu tiên, hãy hỏi tôi về ICP của tôi (ngành nghề, quy mô, giai đoạn, khu vực), ai là người quyết định chi trả và ai là người trực tiếp gặp nỗi đau hằng ngày, những tín hiệu nào được tính là hợp lệ, và những tài khoản nào nằm ngoài danh sách tiếp cận. Lưu lại các câu trả lời đó và dùng cho mọi lần chạy sau.

Với mỗi kết quả khớp: xếp hạng theo mức độ phù hợp và giải thích tín hiệu kèm đường dẫn. Kiểm tra tệp theo dõi giao dịch, Gmail và lịch của tôi để không bao giờ đưa khách hàng hiện tại hoặc cuộc hội thoại đang mở thành khách hàng mới hoàn toàn. Tìm đường kết nối ấm thông qua mạng lưới và các cuộc hội thoại trước đây của tôi, đồng thời nêu rõ tên người kết nối. Soạn nháp một thông điệp mở đầu ngắn gọn theo giọng văn của tôi, bắt đầu bằng tín hiệu vừa tìm được chứ không phải bằng sản phẩm của chúng tôi.

Phân loại toàn bộ thành KEEP, HOLD và DQ kèm một dòng giải thích lý do. Lưu lại danh sách các tài khoản bạn đã xử lý và chỉ báo cáo những tài khoản mới. Nếu không có tài khoản mới nào khớp, hãy gửi một dòng thông báo như vậy.

Đưa các bản nháp vào Gmail Drafts. Không tự ý gửi bất cứ thứ gì, không đưa bất kỳ ai vào chuỗi gửi tự động và không thay đổi CRM của tôi khi chưa hỏi.
```

## Những lưu ý quan trọng cho nhà sáng lập khi bán hàng giai đoạn đầu

- **Không bao giờ tự động gửi.** Các bot nghiên cứu, soạn nháp và chuẩn bị sẵn. Không có gì được gửi đi, đăng tải, xuất bản hay merge cho đến khi được phê duyệt, và nguyên tắc này cũng áp dụng cho việc ghi nhận lên CRM hay chốt hóa đơn. Mọi tin nhắn khách hàng đọc được, tôi đều đọc trước.
- **Ưu tiên giới thiệu ấm hơn mẫu tiếp cận lạnh.** Khi Social Bot tìm thấy một điểm tương tác phù hợp, Outreach Bot sẽ bắt đầu từ chính điểm đó.
- **Tín hiệu quan trọng hơn chức danh.** Chúng ta tiếp cận dựa trên những gì tài khoản đang làm và nỗi đau họ nhiều khả năng đang gặp phải, chứ không phải vì ai đó giữ chức danh VP. Chính tín hiệu mới là thứ khiến tin nhắn đáng để đọc.
- **Phản hồi tôi đưa ra hai lần sẽ trở thành chỉ dẫn được lưu cố định.** Phải sửa cùng một lỗi hai lần nghĩa là đang thiếu một quy tắc, nên Founder Mode sẽ biến chỉnh sửa đó thành một kỹ năng hoặc một quy tắc trong phần cài đặt.
- **Biết rõ phần nào cần giữ lại cho mình.** Các buổi khai thác nhu cầu (discovery), trao đổi về giá và cuộc gọi mà đối tác đồng thiết kế gật đầu đồng ý luôn là phần tôi trực tiếp đảm nhận. Đó là những cuộc trò chuyện dạy tôi cách sản phẩm của mình được bán ra sao. Khi cẩm nang thực chiến từ Sell Bot và Insights Bot bắt đầu lặp lại theo một khuôn mẫu rõ ràng và chính tôi trở thành nút thắt cổ chai về lịch họp, đó chính là tín hiệu để tuyển nhân sự kinh doanh đầu tiên.

Để bắt đầu, hãy cài đặt gói thiết lập Founder Mode trong một môi trường Grok Bot mới. Yêu cầu bot [Thiết lập bán hàng do nhà sáng lập dẫn dắt](https://x.ai/bot/rgNU5t4jZko9RM8u2W17C) hỗ trợ bạn khởi động.
