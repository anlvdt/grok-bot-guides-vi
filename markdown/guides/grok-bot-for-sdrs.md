# Grok Bot cho SDR

> Cách tôi vận hành quy trình outbound cho SDR bằng Cursor và Grok Bot: gói tài liệu nghiên cứu, sàng lọc CLEAR so với FLAG, và các bot chuẩn bị sẵn công việc để tôi trực tiếp gửi.

- **Chuyên mục:** Kinh doanh
- **Ngày đăng:** 24/09/2026
- **Tác giả:** Stefan Markarian
- **Nguồn gốc:** https://x.ai/bot/guides/grok-bot-for-sdrs
- **Bản chuyển ngữ tiếng Việt:** [Lê Ẩn](../CREDITS.md)

---

![Grok Bot cho SDR](../../docs/assets/images/grok-bot-for-sdrs__01_grok_bot_for_sdrs-a063c33e.png)

Tôi là SDR tại SpaceXSI. Trước đây, phần lớn thời gian trong ngày của tôi bị ngốn hết vào công việc outbound: nghiên cứu tài khoản, tìm đúng người liên hệ, viết thông điệp chạm đầu tiên, đưa mọi người vào đúng chuỗi tiếp cận, gửi lời mời kết nối LinkedIn và theo dõi những người đã đăng ký xem demo.

Không việc nào trong số đó quá khó nếu làm một lần. Cái khó là phải làm tất cả những việc đó, cho mọi tài khoản, vào mỗi buổi sáng, trước khi bất kỳ ai đặt được một cuộc gọi.

Giờ đây tôi vận hành toàn bộ quy trình đó kết hợp giữa Cursor và Grok Bot.

Cursor tạo gói tài liệu nghiên cứu và viết nội dung cho điểm chạm đầu tiên. Grok Bot đưa phần việc đó sang Nooks và LinkedIn, kiểm tra những gì đang diễn ra trên các công cụ bán hàng của tôi và vẫn tiếp tục làm việc ngay cả khi tôi đã gập laptop.

Quy trình làm việc cũ của tôi trải dài trên sáu thẻ trình duyệt.

Hex cho tôi thấy mức độ sử dụng sản phẩm. Salesforce và Gong lưu giữ lịch sử tài khoản. Amplemarket hỗ trợ gửi email. Nooks xử lý các chuỗi tiếp cận. LinkedIn dùng để gửi lời mời kết nối.

Đến lúc tôi nghiên cứu xong thì nửa buổi sáng đã trôi qua. Mà tôi vẫn còn phải viết nội dung, tạo bản ghi và chuẩn bị sẵn mọi thứ.

Giờ đây, tôi bắt đầu ngày mới với danh sách công việc đã sẵn sàng để rà soát.

## Quy trình SDR năm bước

**Nghiên cứu:** Các tác tử đám mây của Cursor sử dụng Hex, Salesforce và Gong để dựng nên câu chuyện của tài khoản. Nội dung này bao gồm mức độ sử dụng sản phẩm, các cơ hội từng thua (closed-lost) và những cuộc trao đổi trước đây.

**Tìm kiếm khách hàng tiềm năng:** Chúng tôi tìm những người có vai trò khớp với câu chuyện đó. Các liên hệ ấm và người từng tương tác lại được ưu tiên trước. Chúng tôi chỉ tiếp cận lạnh tới cấp giám đốc (director) khi trách nhiệm công việc thực tế của họ phù hợp.

**Soạn nháp:** Cursor dùng bộ kỹ năng viết và nghiên cứu để soạn nháp các điểm chạm đầu tiên theo đúng giọng văn của tôi. Email luôn bắt đầu từ một tín hiệu thực tế của tài khoản, chứ không phải một mẫu email chung chung.

**Tiếp nhận & sàng lọc:** Khách hàng tiềm năng có thể đến từ danh sách tạo pipeline, gói tin buổi sáng của Cursor hoặc hộp thư đến ChatGTM. Grok Bot kiểm tra xem từng người có đang hoạt động trên Nooks, đang tạm dừng trong Amplemarket hay đã gắn với một cơ hội Giai đoạn 0 (Stage 0) hay chưa. Các liên hệ CLEAR có thể được đưa vào chuỗi ở trạng thái chưa gửi. Các trường hợp FLAG sẽ chờ tôi quyết định.

**Hoàn tất:** Tôi chọn KEEP và bấm gửi từ Nooks. Các lời mời kết nối LinkedIn không kèm ghi chú được gửi riêng. Không có gì tự động gửi đi cả.

Cursor tạo ra phần nghiên cứu và nội dung. Grok Bot đảm nhiệm toàn bộ công việc vận hành phía sau.

## Mỗi bot một nhiệm vụ chuyên biệt

Tôi không dùng một bot đa năng cho mọi việc. Mỗi bot chỉ làm một việc riêng.

**Josh Allen, bot Chánh văn phòng của tôi,** phụ trách quy trình buổi sáng. Cậu ấy chuẩn bị danh sách tạo pipeline tiếp theo, bày sẵn các email hoàn chỉnh trước mặt tôi, theo dõi các yêu cầu demo chưa được phản hồi và sửa lại những liên hệ bị gán nhầm chuỗi. Bản cập nhật buổi sáng của Josh cho tôi biết điều gì đã thay đổi và việc gì cần tôi chú ý.

[Thêm Josh Allen vào Grok Bot](https://x.ai/bot/yS_Mk0VEPhYnttv3GDr4C)

**Contact Man** phụ trách bảng tính khách hàng tiềm năng. Bot duy trì danh sách giữ lại (keeper list), ghi nhận mọi người đã được đưa vào chuỗi và theo dõi những dòng nào đã chuẩn bị xong. Khi Josh đưa ai đó vào chuỗi, Contact Man cập nhật ngay bảng tính để chúng tôi không tiếp cận trùng cùng một người hai lần.

[Thêm Contact Man vào Grok Bot](https://x.ai/bot/hjt7WTPjZaCosdXc-LhFK)

**John Ford** phụ trách gửi lời mời kết nối LinkedIn. Bot gửi lời mời không kèm ghi chú và luôn kiểm tra trước cả giới hạn hằng ngày lẫn số lời mời đang chờ chấp nhận.

[Thêm John Ford vào Grok Bot](https://x.ai/bot/LNvB2DKKvUOUadNF0r26x)

**SFDC Create** và **Sequencer** xử lý việc tạo liên hệ và đổi chuỗi tiếp cận khi luồng thao tác CRM thông thường gặp rắc rối.

Thêm [SFDC Create](https://x.ai/bot/DWIjg4DKKSIKZy1sgRihx) và [Sequencer](https://x.ai/bot/9uJ3Xb3ynLTgyP0klkNZQ) vào Grok Bot.

Các bot phối hợp với nhau mà không cần đẩy từng bước qua tôi. Josh có thể nhờ Contact Man cập nhật bảng tính và nhờ John Ford xử lý LinkedIn ngay trong cùng một lô công việc. Tôi chỉ nhìn thấy kết quả cuối cùng và những gì cần đưa ra quyết định.

## Một buổi sáng cùng Grok Bot

Đây là một ví dụ gần đây về routine (tác vụ định kỳ) buổi sáng của tôi ở vai trò SDR cùng Grok Bot.

Cursor hoàn tất gói tài liệu nghiên cứu và một loạt bản nháp trước khi tôi bắt đầu ngày làm việc. Sau đó, Josh kiểm tra từng liên hệ đối chiếu với Nooks, Amplemarket và Salesforce.

Mỗi liên hệ được xếp vào một trong hai nhóm:

**CLEAR:** An toàn để soạn nháp và đưa vào chuỗi mà chưa gửi.

**FLAG:** Có điểm chưa rõ ràng và tôi cần quyết định hướng xử lý.

Với mỗi liên hệ CLEAR, Josh lấy bản nháp từ Cursor, kiểm tra đối chiếu với các quy tắc viết và đưa vào chuỗi ở trạng thái chưa gửi. Sáu người đã ở trạng thái đang hoạt động ở hệ thống khác, nên các bot giữ nguyên không đụng tới. Ba mươi bốn người rơi vào các trường hợp ngoại lệ và được chuyển sang danh sách rà soát FLAG của tôi. Một trường hợp hoàn toàn sạch sẽ, nên tôi xem lại và bấm gửi luôn. John Ford xử lý phần lời mời kết nối LinkedIn không kèm ghi chú.

Chính quy trình này cũng quyết định đối tượng chúng tôi tiếp cận. Bot so sánh số lượng ghế sản phẩm (product seats) với quy mô đội ngũ kỹ thuật phần mềm của khách hàng. Khi độ phủ sản phẩm đủ mạnh, chúng tôi nhắm tới cấp giám đốc trở lên trong Danh sách Vàng (Golden List). Nếu chưa, chúng tôi tiếp cận từ cấp quản lý trở lên.

Liên hệ CLEAR tiếp tục đi tiếp. Liên hệ FLAG dừng lại chờ duyệt.

Tôi chỉ dành thời gian cho các trường hợp ngoại lệ, chẳng hạn một liên hệ đang tạm dừng trong Amplemarket, một cơ hội giai đoạn đầu trong Salesforce, hoặc hai email gần như giống hệt nhau. Tôi không mất thời gian sao chép dữ liệu sạch qua lại giữa các công cụ.

Các bot cũng dọn dẹp phần việc tồn đọng mà bình thường tôi hay trì hoãn. Có thời điểm 24 liên hệ bị xếp email vào nhầm chuỗi. Josh hoàn tất các bước hiện tại trong chuỗi, chuyển các chức danh kỹ thuật sang thiết lập chỉ gửi email hoặc chỉ gọi điện tương ứng, và lên lịch các cuộc gọi đầu tiên vào chiều hôm sau.

Tôi vẫn nắm quyền với các bản nháp và phê duyệt cuối cùng. Nhưng toàn bộ 24 liên hệ đã được dọn sạch chỉ trong một lượt, và các công việc theo dõi sau đó không bị bỏ sót.

## Những quy tắc giúp đội ngũ vận hành lành mạnh

**Không bao giờ tự động gửi.** Các bot có thể nghiên cứu, soạn nháp, tạo bản ghi và chuẩn bị sẵn công việc. Tôi là người rà soát và bấm gửi.

**Lịch sử tương tác ấm giá trị hơn mẫu gửi lạnh.** Nếu Gong ghi nhận một cuộc trò chuyện thực tế trước đó, email phải bắt đầu từ chính mạch chuyện ấy.

**Độ phủ sản phẩm quan trọng hơn chức danh.** Mức độ sử dụng trên Hex quyết định khi nào một tài khoản đủ điều kiện để tiếp cận cấp giám đốc. Chỉ riêng chức danh cao cấp thôi là chưa đủ.

**Lời mời LinkedIn luôn để trống ghi chú.** Nếu bot không thể xác minh URL hồ sơ chính xác, bot sẽ gắn cờ liên hệ thay vì đoán mò.

**Phản hồi lặp lại trở thành quy tắc.** Văn phong viết, quy trình nghiên cứu, logic chia chuỗi và định dạng email của tôi đều nằm trong các kỹ năng tái sử dụng được giữa Cursor và Grok Bot. Nếu cùng một vấn đề xảy ra hai lần, tôi cập nhật lại chỉ dẫn ngay.

Công việc SDR là một danh sách dài các đầu việc nhỏ cần phải hoàn thành trọn vẹn trước khi bạn tạo ra được tác động thực sự.

Nghiên cứu tài khoản. Lập danh sách khách hàng tiềm năng. Soạn điểm chạm đầu tiên. Tạo liên hệ trên hệ thống. Đưa vào chuỗi. Gửi lời mời LinkedIn. Theo dõi yêu cầu xem demo.

Từng việc nghe có vẻ đơn giản cho đến khi bạn phải làm hết tất cả cho 20 tài khoản trước giờ ăn trưa.

Cursor đảm nhận phần nghiên cứu và viết lách. Grok Bot kiểm tra các hệ thống, tạo bản ghi, đưa liên hệ vào chuỗi, cập nhật bảng tính và xử lý các thao tác trình duyệt kết nối giữa các bước đó.

Không công cụ nào thay thế những quyết định quan trọng. Tôi vẫn tự quyết định có giữ lại một khách hàng tiềm năng bị gắn cờ hay không, cách kết nối lại khi đã có lịch sử trao đổi thực tế trên Gong, và liệu hai liên hệ gần giống nhau có thực sự bị trùng lặp hay không.

Tôi vẫn là người trực tiếp bán hàng. Cursor và các Grok Bot của tôi gánh phần chuẩn bị để tôi dành nhiều thời gian hơn cho nơi tạo ra giá trị lớn nhất.

Nếu bạn là một SDR, hãy kết nối các công cụ bạn đang sử dụng, đưa phần nghiên cứu và soạn nháp vào Cursor, giao quyền điều phối quy trình buổi sáng cho một bot và giữ bước bấm gửi cuối cùng cho chính mình.

Hãy để hệ thống chạy qua đêm. Bắt đầu buổi sáng bằng một danh sách chờ duyệt thay vì một khung chat trống rỗng.

Để bắt đầu, hãy thêm [GTM Account Researcher vào Grok Bot](https://x.ai/bot/marketplace/bots/account-research).
