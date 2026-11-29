# Grok Bot cho hậu mãi (Post-Sales)

> Cách tôi vận hành mảng hậu mãi với một bot Chánh văn phòng, các bot chuyên trách từng tài khoản và những routine (tác vụ định kỳ) giúp chuẩn bị cuộc gọi cũng như ngăn lời hứa bị trôi mất.

- **Chuyên mục:** Kinh doanh
- **Ngày đăng:** 24/09/2026
- **Tác giả:** Blake Schuller
- **Nguồn gốc:** https://x.ai/bot/guides/grok-bot-for-post-sales
- **Bản chuyển ngữ tiếng Việt:** [Lê Ẩn](../CREDITS.md)

---

![Grok Bot cho hậu mãi (Post-Sales)](../../docs/assets/images/grok-bot-for-post-sales__01_grok_bot_for_post_sales-2ae3553f.png)

Tại SpaceXSI, chúng tôi xây dựng Grok Bot để san sẻ khối lượng công việc và giữ mọi thứ luôn tiến triển, ngay cả khi bạn không ngồi trước máy tính. Với mảng hậu mãi (post-sales), điều đó đồng nghĩa phần lớn thời gian trong ngày được dành cho khách hàng — đúng phần việc tôi yêu thích nhất.

Hậu mãi là toàn bộ những gì diễn ra sau khi chốt hợp đồng. Tôi là đầu mối liên hệ chính của khách hàng từ buổi khởi động (kickoff) cho tới lúc gia hạn. Tôi chịu trách nhiệm hướng dẫn đội ngũ khách hàng làm quen ban đầu (onboarding), bảo đảm họ nhìn thấy giá trị thực tế và giúp quá trình triển khai diễn ra êm ái nhất có thể. Đây là công việc mang lại rất nhiều năng lượng.

Điều khó khăn không phải là mối quan hệ với khách hàng, mà là bối cảnh thông tin. Mỗi tài khoản là một núi bản ghi chép cuộc gọi, kênh Slack, chuỗi email, lời mời lịch họp và những lời hứa tôi buột miệng nói qua trong lúc trao đổi — mà tôi lại phụ trách rất nhiều tài khoản cùng lúc.

Grok Bot mang đến cho tôi một đội ngũ tác tử trực chiến 24/7, mỗi tác tử có máy tính riêng. Chúng có bộ nhớ, sử dụng cùng bộ công cụ như tôi và vẫn tiếp tục làm việc trong lúc tôi đang họp liên miên. Chúng không thay thế khía cạnh kết nối con người của công việc. Trái lại, chúng cho tôi thêm thời gian cho phần đó, vì toàn bộ bối cảnh mà trước đây tôi phải tự đi lục tìm nay đã hiện ra sẵn trước cả khi tôi kịp hỏi. Đây là cách toàn bộ hệ thống vận hành.

## Tôi chỉ quản lý duy nhất một bot

Tên cậu ấy là Gus. Gus là bot Chánh văn phòng của tôi, người điều phối toàn bộ các bot khác để tôi giữ lại những phần việc mình yêu thích: xây dựng mối quan hệ, hoạch định chiến lược cho từng tài khoản, gặp gỡ trực tiếp, quyết định việc nào quan trọng hôm nay và giữ quyền phê duyệt cuối cùng cho bất cứ thứ gì gửi ra dưới tên tôi.

Gus ra đời vì trước đó tôi từng thử tự mình điều hành hai mươi tác tử cùng lúc, và mọi thứ trở nên quá tải. Hai mươi cửa sổ chat, hai mươi cá tính khác nhau, tất cả đều đòi tôi phản hồi. Giờ tôi chỉ nói chuyện với một bot duy nhất. Nếu bạn chưa nhận ra cho đến cuối bài viết này thì bật mí nhé: tôi là người mê mèo.

Đằng sau Gus là cả một dàn bot dự bị mà tôi đã xây dựng dần trong vài tuần:

- **Follow-ups** lưu giữ mọi bản nháp đang chờ tôi duyệt và ghi nhớ chuyện gì đã xảy ra với từng bản.
- **Account specialists (các bot chuyên trách tài khoản),** mỗi tài khoản một bot, với nhiệm vụ duy nhất là hiểu khách hàng đó hơn cả chính tôi.
- **Ink** viết email và tin nhắn Slack theo đúng văn phong của tôi.
- **Questions** được kết nối thẳng vào kho tài liệu của chúng tôi, sẵn sàng trả lời bất cứ câu hỏi nào của khách hàng về sản phẩm.
- **Career** gửi cho tôi nhận xét hằng tuần và âm thầm lưu lại danh sách các thành tích của tôi.
- **Scout** đọc các kênh Slack nội bộ giúp tôi để tôi không phải tự lướt xem.

Có những ngày trôi qua mà tôi không cần mở lấy một khung chat nào trong số đó. Chúng ghi nhớ chỉ dẫn của tôi, báo cáo lại cho Gus, và Gus quyết định việc gì mới thực sự cần tôi can thiệp. Phía sau còn cả tá bot khác mà tôi đã không đụng tới suốt nhiều tuần — và đó chính xác là cách tôi muốn hệ thống vận hành.

## Máy tính riêng của bot

Các plugin đảm nhận những hệ thống đã có sẵn trình kết nối: lịch, Slack, email, tài liệu, bản ghi chép cuộc gọi. Ngoài ra, Grok Bot còn có máy tính riêng để xử lý mọi công cụ chưa có plugin thiết lập sẵn. Tôi đăng nhập các bot vào những công cụ mình đang dùng, chúng thao tác hệt như cách tôi làm và vẫn tiếp tục chạy ngay cả khi tôi gập laptop.

Những việc khác mà các tác tử của tôi dùng máy tính riêng để thực hiện:

- Xem qua LinkedIn trước một cuộc gọi đầu tiên
- Truy cập các trang nội bộ mà tôi có quyền vào nhưng chưa có trình kết nối nào hỗ trợ. Tôi chỉ cần đưa đường dẫn trang cho bot thay vì phải sao chép dán nội dung vào khung chat.
- Rà soát bộ slide (deck review). Tôi nhờ Gus mở tệp PowerPoint lên và nhận xét xem phần trình bày trực quan chỗ nào ổn, chỗ nào chưa.
- Chụp ảnh màn hình và quay video ngắn thao tác màn hình, để một câu hỏi dạng "làm thế nào để..." từ khách hàng được giải đáp bằng hình ảnh trực quan thay vì ba đoạn văn dài dòng.

## Các routine (tác vụ định kỳ)

Đây là một trong những phần tôi thích nhất ở Grok Bot. Một routine có điều kiện kích hoạt — theo lịch cố định hoặc theo sự kiện — và tự chạy bất kể tôi có online hay không.

Phần lớn các lượt chạy giám sát của tôi không tạo ra thông báo nào, và đó là thiết kế có chủ đích. Một routine biết tự chạy, tự quan sát rồi kết luận rằng tôi chưa cần biết đến nó chính là đang làm tốt nhiệm vụ của mình.

Dưới đây là danh sách các routine của tôi:

1. **Bản tin đầu ngày (Daily brief)**, 8:30 các ngày trong tuần. Lịch họp, Slack và bản ghi chép cuộc gọi được gộp gọn thành một bản tóm tắt duy nhất giúp tôi mở đầu ngày mới với đúng những việc cần tập trung. Đây là cách tuyệt vời để bắt đầu ngày làm việc một cách đồng bộ với mọi đầu việc phải xử lý.
2. **Chuẩn bị trước mỗi cuộc gọi (Before-every-call prep).** Kiểm tra mỗi 15 phút nhưng chỉ viết thẻ chuẩn bị khi cuộc gọi còn cách 15 đến 35 phút, nhờ vậy thẻ thông tin xuất hiện vừa kịp lúc. Nội dung gồm những ai được mời và ai thực sự xác nhận tham gia, một mục tiêu cốt lõi cần đạt được sau cuộc gọi, vài điểm trao đổi kèm liên kết và danh sách ngắn những điều cần tránh nhắc tới.
3. **Lời hứa chưa hoàn thành (Unfinished promises)**, lúc 9 giờ, 1 giờ và 4 giờ. Tổng hợp những việc tôi từng hứa sẽ làm, kèm đường dẫn quay lại đúng chỗ tôi đã hứa nếu cần đối chiếu. Việc nào xong rồi sẽ tự động biến mất khỏi danh sách.
4. **Yêu cầu chưa có hồi âm (Unanswered asks)**, mỗi 15 phút. Chỉ rà soát những tin nhắn tôi đã gửi mà chưa nhận được phản hồi, và chỉ đưa lên những trường hợp mà bước tiếp theo thuộc về tôi. Bot không bao giờ tự trả lời thay tôi. Hầu hết các lượt chạy đều diễn ra trong im lặng.
5. **Theo dõi điểm sáng (Visibility watch)**, các buổi sáng trong tuần. Tìm một thành công của khách hàng đáng chia sẻ với toàn công ty và soạn sẵn một bài đăng để tôi có thể sao chép sử dụng.
6. **Cảnh báo tụt giảm mức độ sử dụng (Exhaust watch)**, các buổi sáng trong tuần. Quét các tài khoản đang hoạt động để phát hiện dấu hiệu lao dốc về mức sử dụng hoặc một vụ việc leo thang căng thẳng đang âm ỉ.
7. **Bảng điều khiển thứ Sáu (Friday dashboard).** Tạo mới biểu đồ nhiệt sức khỏe tài khoản cùng biểu đồ xu hướng và lưu vào tệp theo dõi trên Drive, để sáng thứ Sáu tôi chỉ cần mở một màn hình duy nhất là thấy ngay mình cần dồn sức vào đâu.
8. **Quét tự cải thiện (Self-improvement scan)**, các ngày thứ Tư. Gus tự kiểm toán chính mình: routine nào chạy mà bị tôi phớt lờ, việc gì tôi đã phải nhờ thủ công tới ba lần, quy trình nào nên có mà hiện vẫn chưa tồn tại. Cậu ấy đề xuất cách sửa, còn tôi chỉ việc gật hoặc lắc.

![Bảng tin buổi sáng của bản tóm tắt hằng ngày, hiển thị các cuộc gọi, một hành động trọng tâm, các điểm nghẽn và thư cần gửi cho từng tài khoản](../../docs/assets/images/grok-bot-for-post-sales__02_02-daily-brief-morning-board-b4eeac95.png)

![Các bản nháp Gmail được chuẩn bị sẵn cho những lời hứa chưa hoàn thành, chưa có thư nào bị gửi đi](../../docs/assets/images/grok-bot-for-post-sales__03_03-unfinished-promises-gmail-drafts-56bcd94d.png)

![Biểu đồ nhiệt sức khỏe tài khoản ngày thứ Sáu trên tất cả các tài khoản đang hoạt động](../../docs/assets/images/grok-bot-for-post-sales__04_04-friday-dashboard-account-health-heatmap-60ae582c.png)

## Khi một tài khoản khiến tôi ngập đầu

Có những ngày một tài khoản vượt ngoài tầm kiểm soát của tôi. Quá nhiều luồng trao đổi, quá nhiều người liên quan, và tôi mất dấu không biết mình đang nợ ai việc gì. Thế là tôi mở Gus và gõ đúng câu này: "Tôi đang quá tải với tài khoản X."

Cậu ấy kể cho tôi một câu chuyện cười trước tiên. Tại sao ư? Vì tôi đang bị ngợp, và sao lại không chứ.

Sau đó cậu ấy gom toàn bộ dữ kiện lại: những gì thực sự đã diễn ra qua các bản ghi chép cuộc gọi, lịch họp và Slack; những gì tôi đã hứa và hứa với ai; cùng các bước tiếp theo cần làm ngay.

![Ghi chú của Gus khi một tài khoản trở nên quá tải: một câu chuyện cười, tình hình đang diễn ra và việc cần làm tiếp theo](../../docs/assets/images/grok-bot-for-post-sales__05_05-account-underwater-overwhelmed-note-90db3843.png)

## Một ngày làm việc thực tế

**8:30.** Bản tin đầu ngày đã chờ sẵn. Bốn cuộc gọi, sáu tài khoản, ba thư cần gửi và một cảnh báo: mức sử dụng ở một tài khoản sụt giảm một phần ba trong tuần trước.

**9:26.** Thẻ chuẩn bị cho cuộc họp lúc 9:45 được gửi tới tôi. Ai sẽ có mặt trong phòng họp, và những đầu việc theo dõi nào tôi vẫn chưa nhận được hồi âm.

**9:45 đến 11:30.** Thời gian dành cho khách hàng. Tôi họp liên tiếp từ cuộc này sang cuộc khác và cứ mỗi lần rời một cuộc gọi là bản ghi chép lập tức được nạp về, bản tóm tắt được soạn nháp, nghiên cứu cho các câu hỏi họ vừa đặt ra được thực hiện xong, và các tài liệu tôi hứa gửi cũng được tạo sẵn.

**11:30.** Gus đã có sẵn ba bản tóm tắt cuộc gọi và các email phản hồi đang nằm gọn trong mục thư nháp Gmail của tôi, kèm cập nhật nhanh về cảnh báo khách hàng từ buổi sáng. Tôi chỉnh nhẹ lại các bản tóm tắt rồi bấm gửi. Phần chênh lệch giữa bản nháp và nội dung thực gửi được phản hồi ngược lại cho Ink để học hỏi.

**2:10 chiều.** Một khách hàng đặt câu hỏi trong kênh Slack; bot Questions của tôi soạn sẵn câu trả lời kèm nguồn dẫn và tôi chỉ việc bấm gửi khi rảnh tay. Một cuộc gọi khác kết thúc với yêu cầu tính năng mới; Scout nắm rõ quy trình nội bộ của chúng tôi, Gus soạn nháp, tôi đăng lên hệ thống, rồi một lời nhắc nhẹ báo tôi liên hệ lại với trưởng nhóm CNTT chưa từng trả lời câu hỏi về SSO của tôi.

**4:30 chiều.** Phần chuẩn bị cho ngày mai từ Gus, cộng thêm danh sách ngắn những việc cần làm tối nay trước khi tôi tắt máy. Tôi xử lý xong rồi gập laptop lại. Career âm thầm ghi lại vài phản hồi từ các cuộc gọi trong ngày để tổng hợp vào cuối tuần.

Tôi cũng xây dựng các routine hằng tuần. Mỗi thứ Tư có một đề xuất tự cải thiện chờ tôi duyệt có hoặc không. Mỗi thứ Sáu bảng điều khiển tự động cập nhật. Còn cuối tuần thì các tác tử nghỉ ngơi yên tĩnh. Gus vẫn để mắt theo dõi và sẽ nhắn riêng cho tôi nếu có việc gì khẩn cấp phát sinh.

Thành công được đo bằng lượng thời gian tôi thực sự được ngồi cùng khách hàng, trong khi Grok Bot vận hành trơn tru cả hệ thống ở hậu trường.

## Nhiều thời gian hơn trong phòng họp cùng khách hàng

Grok Bot đã thay đổi tận gốc nơi tôi dồn sự chú ý. Tôi bước vào phòng họp với khách hàng khi đã nắm rõ mọi diễn biến kể từ buổi gặp trước, và tôi có thể gửi thư theo dõi nhanh hơn, chính xác hơn vì danh sách lời hứa nằm trong tay Gus — mà Gus thì không bao giờ quên.

Tôi vẫn làm trọn vẹn mọi công việc xây dựng mối quan hệ. Thực tế là tôi làm phần việc đó nhiều hơn trước, với ít gánh nặng chắp vá lại dữ kiện hơn hẳn. Tôi không tự động hóa công việc của mình. Tôi chỉ ngừng tiêu tốn giờ đầu tiên mỗi ngày để chạy theo bối cảnh thông tin.

**Nếu bạn muốn tự xây dựng một phiên bản như thế cho công việc của mình**

Tôi bắt đầu bằng một đoạn ghi âm giọng nói kể về một ngày làm việc của mình. Tôi nói suốt hơn mười phút về cách mình phân bổ thời gian, những việc mình thích làm, những việc mình ngán phải đụng vào và những phần việc tôi kiên quyết không giao cho tự động hóa. Sau đó gửi đoạn đó cho bot của bạn và yêu cầu bot dựng cho bạn một hệ thống giúp cuộc sống nhẹ nhàng hơn.

Nếu muốn đi đường nhanh hơn, hãy mở tác tử đầu tiên của bạn lên, gửi cho nó bài viết này để lấy cảm hứng, và yêu cầu nó biến nội dung này thành một cẩm nang thực chiến để tự vận hành theo.

Hãy tiếp tục học hỏi từ nhau nhé.
