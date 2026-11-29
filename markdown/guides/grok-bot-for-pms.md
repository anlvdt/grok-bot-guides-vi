# Grok Bot dành cho PM

> Lần đầu tiên, một PM có thể sở hữu đội ngũ báo cáo trực tiếp cho mình. Danh sách việc cần chú ý, xuất xưởng phần mềm, và những con bot tôi thực sự đang vận hành.

- **Chuyên mục:** Sản phẩm
- **Ngày đăng:** 15/08/2026
- **Tác giả:** Kevin Niparko
- **Nguồn gốc:** https://x.ai/bot/guides/grok-bot-for-pms
- **Bản chuyển ngữ tiếng Việt:** [Lê Ẩn](../CREDITS.md)

---

Một trong những bí mật ai cũng biết về quản lý sản phẩm là phần lớn PM thực chất chẳng quản lý ai cả.

PM thường quản lý một sản phẩm, và làm việc xuyên suốt với nhiều người cũng như nhiều nhóm (thiết kế, kỹ thuật, khoa học dữ liệu, marketing, hỗ trợ khách hàng) để đạt mục tiêu. Lý do khiến câu cửa miệng "mini-CEO của sản phẩm" nghe thật nhảm nhí là vì chẳng có ai báo cáo (hay phải nghe lời!) vị mini-CEO đó cả.

Năm 2026, vai trò của PM đang biến chuyển mạnh mẽ, kéo theo cả bộ công cụ làm sản phẩm. Hiện có rất nhiều công cụ giúp PM mở rộng từ một "người nghĩ ý tưởng" thành người trực tiếp xây dựng toàn diện cả sản phẩm, thiết kế, kỹ thuật và GTM.

Tại SpaceXSI, đội ngũ sản phẩm của chúng tôi trực tiếp viết và đẩy code, dựng prototype cho ý tưởng mới, và làm việc theo các nhóm nhỏ để xây dựng những sản phẩm đầy tham vọng. Tôi đã thử nhiều công cụ lập trình AI và các tác tử xử lý công việc tri thức tổng quát cho công việc PM, và Grok Bot chắc chắn là thay đổi lớn nhất trong quy trình làm việc của tôi năm nay.

Tôi đã dùng Grok Bot trong nội bộ vài tháng trước khi ra mắt để xây dựng chính sản phẩm này. Đúng là nó có đường cong học tập nhất định, nhưng một khi đã nắm bắt được thì nó mang lại sức mạnh rất lớn và dùng cực kỳ cuốn nếu bạn thích tự tay xây dựng.

**Grok Bot là gì?** Grok Bot là một đội ngũ các tác tử luôn trực chiến, có máy tính riêng, biết học hỏi và khuếch đại công việc của bạn. Vì vậy, có lẽ là lần đầu tiên, nếu bạn là PM, giờ đây bạn đã có thể sở hữu một "đội ngũ" (gồm các tác tử) báo cáo trực tiếp cho mình và giúp bạn xuất xưởng sản phẩm.

Đây là phiên bản ngắn gọn về cách tôi đang dùng Grok Bot với tư cách PM tại SpaceXSI. Bên dưới là phần chia sẻ kỹ hơn về những gì đã hiệu quả, những gì chưa ổn, và một số quyết định thiết kế bạn nên cân nhắc khi là PM mới bắt đầu với Grok Bot.

## Một vài tình huống sử dụng Grok Bot đậm chất PM

**Danh sách ưu tiên → danh sách việc cần chú ý**

Nhiều PM lập mục tiêu tuần hoặc danh sách ưu tiên rồi chúng nhanh chóng trở nên lỗi thời. Thay vì tạo một "danh sách ưu tiên" (vốn sẽ lạc hậu ngay giữa guồng quay hỗn loạn trong ngày), tôi bắt đầu để Grok Bot theo dõi sự chú ý của mình trên Slack, email và các cuộc họp / Granola để tạo ra một thứ khác biệt: "danh sách việc cần chú ý".

Tôi có đang hoạt động sôi nổi trong hàng loạt kênh xử lý sự cố không? Tôi có đang phối hợp với đội tuyển dụng để chốt một ứng viên không? Có ai vừa gửi cho tôi một bài blog ra mắt sản phẩm để duyệt không? Bot Chánh văn phòng của tôi quan sát toàn bộ công việc đang diễn ra và duy trì một danh sách ưu tiên ngầm định theo đúng nhịp làm việc của tôi.

PM thường làm việc xuyên suốt nhiều nhóm và bối cảnh khác nhau. Tôi nhận thấy những gì mình thực sự đang trao đổi và xử lý trong ngày phản ánh bức tranh trực tiếp về điều gì quan trọng tốt hơn nhiều so với việc cố cập nhật thủ công một danh sách ưu tiên.

Thứ này giống như một khái niệm làm việc mới: "danh sách việc cần chú ý". Nó khác với tập hợp mục tiêu, danh sách ưu tiên hay danh sách việc cần làm ở chỗ nó tự hình thành từ chính công việc và sự chú ý của bạn. Tôi thấy nó hữu ích theo hai cách:

1. Các tác tử có thể dùng danh sách việc cần chú ý làm bộ lọc. Suốt cả ngày có hàng nghìn tin nhắn Slack và email có thể làm xao nhãng hoặc cần tôi xử lý, nên các tác tử dùng danh sách này để điều hướng sự chú ý của tôi tới đúng những luồng trao đổi liên quan đến việc tôi đang tập trung.
2. Bạn có thể so sánh giữa ưu tiên và mục tiêu đã đề ra với những gì bản thân thực sự đang dồn tâm sức.

**Cách thiết lập:** "Tạo một danh sách việc cần chú ý: mỗi giờ một lần, rà soát email, Slack, Granola và lịch làm việc rồi lập một danh sách súc tích các dự án tôi đang tập trung kèm trạng thái hiện tại và việc cần làm tiếp theo."

**Cách sử dụng:** "Xem lại danh sách việc cần chú ý của tôi và lưu trữ mọi email không liên quan đến danh sách trọng tâm." "Tuần này tôi đã dành thời gian vào những việc nào mà từ giờ có thể giao bớt cho một tác tử?"

**Nghiên cứu ý tưởng sản phẩm mới**

Các đội ngũ sản phẩm đang nắm giữ một tập dữ liệu ngày càng phình to, cực kỳ hữu ích để hiểu sản phẩm mới hoặc những khoảng trống ở sản phẩm hiện tại. Mọi cuộc họp với khách hàng đều được ghi âm và chép lời bằng Granola và Gong. Chúng tôi cũng có mặt trong các kênh Slack của khách hàng, nơi phản hồi sản phẩm đổ về liên tục.

Nhà nghiên cứu người dùng xuất sắc của chúng tôi, Stan, đã xây dựng một cơ sở dữ liệu chứa mọi buổi phỏng vấn, insight người dùng và bản tổng hợp. Dữ liệu sử dụng và gói đăng ký nằm trong Databricks. Ticket hỗ trợ nằm trong Plain hoặc Intercom. Các quyết định sản phẩm phức tạp được ghi chép trên Notion.

![Nghiên cứu xuyên suốt ngữ cảnh khách hàng](../../docs/assets/images/grok-bot-for-pms__01_grok-bot-guides-grok-bot-for-pms-03-research-7b0a461c.jpg)

Thách thức nằm ở việc biến toàn bộ ngữ cảnh thô này thành dữ liệu mà các tác tử đọc hiểu được, rồi dùng nó để định hình và dẫn dắt hướng đi sản phẩm về sau. Những khách hàng doanh nghiệp mới làm quen ban đầu (onboarding) gần đây nào đang dùng một tính năng nhất định? Khách hàng đang bị chững lại ở điểm nào trong phễu? Giờ đây, các tác tử có thể trả lời những câu hỏi đó và định hướng sản phẩm theo cách toàn diện hơn nhiều bằng cách tổng hợp thông tin xuyên suốt các nguồn dữ liệu thô.

Cách thiết lập: đảm bảo bạn đã bật plugin cho tất cả công cụ cốt lõi nơi lưu giữ ngữ cảnh khách hàng, và đăng nhập xác thực vào bất kỳ hệ thống nào trên VM chưa có MCP.

**Xuất xưởng sản phẩm**

Điều khiến tôi bất ngờ nhất là Grok Bot giỏi đến mức nào trong việc thực sự xuất xưởng phần mềm. Hiện tại, Grok Bot đóng góp tỷ lệ phần trăm hai chữ số trong tổng số PR nội bộ được merge của chúng tôi.

Các tác tử Grok Bot có thể sử dụng Cloud Agents, vận hành trong một môi trường được trang bị sẵn codebase, các gói phụ thuộc, secret và mọi thứ cần thiết để tác tử tự kiểm thử thành quả của mình.

Với một PM, điều này cho phép bạn vận hành ở tầng trừu tượng cao hơn. Thay vì tự tay xoay xở từng luồng việc hay tung hứng nhiều tác tử đơn lẻ, bạn có thể truyền đạt những mục tiêu phức tạp hơn nhiều cho một tác tử Grok Bot, để nó tự phân rã và phân bổ công việc cho các tác tử khác, rồi rà soát và tích hợp đầu ra theo những cách mới.

Với Grok Bot, các mô hình tiên phong và môi trường cloud agent phù hợp, PM có thể đảm nhận những dự án xây dựng tham vọng hơn rất nhiều. Chi tiết về cách tôi thiết lập đội ngũ tác tử kỹ thuật của mình ở bên dưới.

## Đội ngũ Grok Bot của tôi

- **Bot Chánh văn phòng:** lịch làm việc, Slack, hộp thư đến. Con bot tổng quát duy nhất. Giữ im lặng nếu không có gì thay đổi.
- **Quản lý kỹ thuật (Emily):** không viết code. Phân rã đầu việc, giao việc cho các tác tử kỹ sư IC, và kiểm tra đầu ra đối chiếu với mục tiêu.
- **Kỹ sư (×5):** các tác tử kỹ sư khởi chạy Cloud Agents và nhận việc từ EM.
- **Chuyên viên phân tích dữ liệu (Ashley):** kho dữ liệu, biểu đồ, theo dõi mục tiêu. Xem lại bảng điều khiển vào mỗi buổi sáng.
- **PM Pete:** viết RFC, nghiên cứu, tổng hợp phản hồi, tài liệu. Bám sát trực tiếp công việc. Xử lý cả phần cứng nữa.
- **Chuyên viên tuyển dụng:** tìm kiếm nhân tài tiềm ẩn và điều phối các vòng tuyển dụng.

### Bot Chánh văn phòng (Tổng quát)
Đây là con bot phụ trách lịch làm việc, Slack và hộp thư đến của tôi. Xử lý việc hằng ngày nói chung. Trực tiếp nắm giữ danh sách việc cần chú ý.
*Ví dụ:* Bot Chánh văn phòng đọc Slack suốt cả ngày và liên tục cập nhật danh sách trọng tâm của tôi. Mỗi giờ nó tự lưu trữ các email Gmail trừ phi luồng thư có nhắc tên tôi và khớp với danh sách đó. Tuần trước nó gửi các khung lịch giữ chỗ và hỏi tôi chọn giờ bắt đầu. Tôi bảo 10 giờ sáng. Nó tự dời lịch giữ chỗ ngay.
*Mẹo nhỏ:* một trong những phàn nàn lớn nhất về LLM là viết văn dở. Hãy bảo nó tự soạn một bộ hướng dẫn văn phong cá nhân từ hộp thư đã gửi và tin nhắn Slack của bạn, rồi đọc mẫu đúng luồng trao đổi đó trước khi soạn nháp để giọng văn nghe giống hệt bạn chứ không giống bot.
Tôi vẫn giữ quyền duyệt cuối cùng đối với mọi email gửi ra ngoài, việc mua sắm bất cứ thứ gì, hoặc các thao tác mang tính hủy dữ liệu như xóa.

### Quản lý kỹ thuật (Quản lý)
Tiếc là EM của tôi không được phép viết code! Chỉ quản lý thôi.
EM chịu trách nhiệm phân rã công việc kỹ thuật, giao việc và quản lý các tác tử kỹ sư IC, đồng thời xác thực đầu ra đối chiếu với mục tiêu.
Tôi đã cho EM của mình làm quen ban đầu (onboarding) bằng cách đọc toàn bộ tin nhắn Slack của @danielstjules để học xem tiêu chuẩn xuất sắc trông như thế nào.

### Nhiều kỹ sư (Kỹ thuật)
EM giao việc xuống cho các tác tử kỹ sư IC. Hiện tại tôi có một đội gồm năm bot, nhưng bạn có thể tạo bao nhiêu tùy thích.
Các tác tử kỹ sư này dùng Cloud Agents bên dưới, có thể điều phối nhiều Cloud Agents cùng lúc, xác thực và kiểm thử đầu ra, đồng thời phối hợp công việc với nhau.
Đúng nghĩa tác tử nối tiếp tác tử từ trên xuống dưới.

### Khoa học và phân tích dữ liệu (Dữ liệu)
Đây là con bot tôi dùng nhiều nhất. Được kết nối thẳng vào kho dữ liệu, tôi yêu cầu chuyên viên phân tích dữ liệu của mình chủ yếu giao tiếp với tôi qua các biểu đồ được tổng hợp chỉn chu.
Trong ngày, tôi thường nảy ra hàng loạt câu hỏi có thể giải đáp bằng dữ liệu. Trước đây những câu hỏi này đành bỏ ngỏ vì rào cản để hỏi và tìm câu trả lời quá lớn.
Tôi không xem đây là thứ thay thế đội ngũ khoa học dữ liệu hay phân tích dữ liệu truyền thống. Chúng tôi vẫn có nhiều bài toán hóc búa, mơ hồ đòi hỏi gu thẩm định và khả năng diễn giải ở trình độ cao. Nhưng với các câu hỏi mang tính chiến thuật hơn, hoặc những câu hỏi từng được giải đáp trước đó nhưng cần làm mới hay bóc tách theo góc nhìn hơi khác một chút, giờ đây tôi quay sang hỏi Grok Bot.

### PM Pete (Sản phẩm)
Tôi luôn ao ước có một cộng sự sản phẩm kề vai sát cánh. Phần lớn công cụ thất bại vì chúng đứng ngoài cuộc chơi. PM Pete là lựa chọn mặc định của tôi cho các hoạt động khám phá sản phẩm nói chung: ý tưởng sản phẩm mới, nghiên cứu, phản hồi, tài liệu. Các bản RFC và đánh giá sản phẩm đọc lên nghe đúng chất một PM thực thụ, chứ không phải một thực tập sinh tóm tắt lại Slack.
*Ví dụ:* biến một cuộc thảo luận trên kênh, luồng chat hoặc tin nhắn riêng về việc tách tính năng thành một bản RFC (P0–P2) có kèm trích dẫn.
Chúng tôi thậm chí còn bắt đầu mày mò làm phần cứng cùng nhau. PM Pete đã tìm giúp một linh kiện Raspberry Pi bị thiếu và đặt mua trên Amazon, sau đó hướng dẫn tôi cách đấu dây lắp ráp.

## Tại sao không dùng một tác tử duy nhất?

Có lẽ câu hỏi thiết kế lớn nhất là nên dùng một tác tử toàn năng duy nhất hay nhiều tác tử chuyên biệt. Cách tôi sử dụng Grok Bot đi ngược lại mô hình phổ biến hiện nay là một ô nhập văn bản trống trơn với một tác tử đa năng mà về lý thuyết phải làm được mọi thứ.

Tôi thấy việc chia nhỏ khối lượng công việc cho các tác tử chuyên biệt rất hữu ích vì vài lý do:

- **Dễ gọi đúng người đúng việc.** Bạn biết rõ ai làm việc gì.
- **Xử lý song song.** Nhiều tác tử cùng làm việc đồng thời trên các đầu việc riêng biệt, và phối hợp với nhau ở những việc chung.
- **Bộ nhớ phân vùng theo phạm vi.** Mỗi tác tử tích lũy những kinh nghiệm khác nhau trong quá trình làm việc.

Ngoài những lý do đó ra, nhìn chung tôi thấy làm việc với các tác tử khác nhau như vậy thú vị hơn hẳn.

## Một vài bài học rút ra

1. **Tác tử có tên riêng, bộ nhớ tách biệt.** Mỗi tác tử có một mục tiêu hoặc sứ mệnh rộng nhưng sở hữu bộ nhớ phân vùng đúng với loại công việc của mình. Bot Chánh văn phòng không nên đi gỡ lỗi các bài eval điều khiển máy tính. Tác tử eval cũng không đi lưu trữ email giúp tôi.
2. **Tác tử học ngay trong lúc làm.** Tác tử có thể học từ công việc trước đây của bạn, và bạn có thể tiếp tục dạy thêm cho chúng. "Đọc lại các tin nhắn Slack trước đây của tôi và xây dựng bộ hướng dẫn văn phong Slack cho tôi" là câu chỉ dẫn có đòn bẩy cao nhất mà tôi từng khám phá ra.
3. **Tác tử không nên gây ồn ào.** Các tác tử Grok Bot có thiên hướng chủ động hành động nhưng đôi khi cũng báo cáo quá đà. Hãy yêu cầu chúng giữ im lặng trừ phi có việc cần bạn chú ý để giảm xao nhãng và nhiễu thông tin.
4. **Con người nắm những việc quan trọng.** Hiện tại, tôi vẫn tự mình gửi phần lớn tin nhắn và trực tiếp biên tập hầu hết tài liệu cũng như ý tưởng. Vừa để loại bỏ văn phong máy móc, vừa vì tôi nhận thấy mọi người muốn biết người gửi đã thực sự dành thời gian suy nghĩ thấu đáo về yêu cầu đó.

Nếu bạn là PM đang dùng Grok Bot, tôi rất muốn biết bạn đang vận hành những tác tử nào để dùng thử theo.
