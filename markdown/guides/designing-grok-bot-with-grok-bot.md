# Thiết kế Grok Bot bằng chính Grok Bot

> Cách một nhà thiết kế sử dụng các tác tử Grok Bot luôn sẵn sàng hoạt động để khám phá nhiều ý tưởng hơn, làm việc với tài nguyên sản phẩm thật và giữ quyền đánh giá của con người trong vòng lặp.

- **Chuyên mục:** Thiết kế
- **Ngày đăng:** 24/08/2026
- **Tác giả:** John Bai
- **Nguồn gốc:** https://x.ai/bot/guides/designing-grok-bot-with-grok-bot
- **Bản chuyển ngữ tiếng Việt:** [Lê Ẩn](../CREDITS.md)

---

Tại SpaceXSI, chúng tôi đang xây dựng những tác tử có thể tiếp nhận một ý tưởng và bắt tay vào hiện thực hóa nó ngay lập tức. Với các nhà thiết kế, điều đó làm thay đổi hoàn toàn những gì đáng để thử nghiệm và khám phá.

Thiết kế vốn luôn là quá trình định hình cho một ý tưởng: tạo ra một thứ gì đó, phản hồi với nó, rồi chỉnh sửa cho đến khi cảm thấy ưng ý. Khi việc tạo mẫu trở nên dễ dàng hơn, chúng ta có thể thử nhiều hướng đi hơn, phản hồi sớm hơn và để ý tưởng tự bộc lộ xem nó muốn phát triển thành gì thay vì phải chốt cứng mọi thứ ngay từ đầu.

Tôi đã dùng chính Grok Bot để thiết kế Grok Bot. Và dù điều này không thay thế các công cụ hiện có trong bộ đồ nghề của tôi, việc sử dụng các tác tử thiết kế AI đã thay đổi cả tốc độ tôi hiện thực hóa một ý tưởng lẫn số lượng ý tưởng mà tôi sẵn sàng bắt tay vào khám phá ngay từ đầu.

Grok Bot mang đến cho tôi một đội ngũ tác tử thiết kế AI luôn túc trực với máy tính riêng của chúng. Chúng có bộ nhớ, biết dùng công cụ và có thể đưa công việc đi trọn vẹn từ ý tưởng ban đầu đến sản phẩm hoàn thiện. Chúng vẫn tiếp tục làm việc ngay cả khi tôi rời khỏi bàn làm việc, điều này rất quan trọng vì cảm hứng thường đến vào những lúc tôi không ngồi trước máy tính.

## Gặp gỡ đội ngũ bot của tôi

![Các bot thiết kế của John: Experiments, Motion God, Figma Bro và Devbot](../../docs/assets/images/designing-grok-bot-with-grok-bot__01_grok-bot-guides-designing-grok-bot-with-grok-bot-meet-the-team-b9959c98.gif)

**Figma Bro** xử lý các đầu việc dàn dựng lặp đi lặp lại trong Figma. **Motion God** giúp tôi tạo nguyên mẫu chuyển động ngay khi tôi mô tả cảm giác tương tác mong muốn. **Experiments** là nơi tôi gửi gắm những ý tưởng muốn biến thành hình hài cụ thể trước khi biết chính xác chúng sẽ trở thành gì. **Devbot** giải đáp các câu hỏi kỹ thuật và giúp những bot khác hiểu một ý tưởng cần được lập trình thực tế ra sao.

Tên gọi đã nói rõ vai trò của từng bot, nhưng chúng không làm việc tách rời nhau. Các tác tử thiết kế của tôi có thể trao đổi nhóm với nhau, phân công từng phần của dự án rồi ghép kết quả lại. Dưới đây là ba ví dụ gần đây.

## Experiments: cứ bắt tay vào làm thôi

Một trong những ý tưởng đầu tiên tôi muốn khám phá là làm sao để gọi Bot mọi lúc, mọi nơi. Tôi muốn thử các phím tắt, điểm truy cập ở cấp hệ điều hành cùng nhiều cách kích hoạt khác, nên đã giao cho Experiments thực hiện một loạt thử nghiệm về khả năng truy cập Bot xung quanh môi trường làm việc.

Phương án đầu tiên đặt Bot ngay vào phần notch của máy Mac. Nó có thể nằm gọn ở một vị trí cố định trong lúc xử lý việc, nhô ra khi có điều cần chú ý và mở rộng thành một không gian làm việc nhỏ khi tôi muốn xem thêm. Cách này tạo cho tác tử một ngôi nhà riêng mà không bắt tôi phải mở thêm một cửa sổ nào nữa.

**Video minh họa — Bản thử nghiệm đặt Grok Bot ngay trong phần notch của máy Mac.:** [Xem clip (.mp4)](../../docs/assets/videos/grok-bot-guides-designing-grok-bot-with-grok-bot-baby-sand-demo-22c1ed27.mp4)
> Clip demo giao diện minh họa ý tưởng đặt Grok Bot vào phần khuyết (notch) trên màn hình Mac: bot ẩn gọn tại một vị trí cố định khi chạy nền, tự nhô ra lúc có việc cần chú ý và mở rộng thành khung làm việc nhỏ khi người dùng muốn xem thêm chi tiết mà không cần mở thêm cửa sổ riêng.

Phương án thứ hai cho Bot ló mặt từ góc màn hình desktop khi di chuột qua. Cách này tạo cảm giác ít giống một giao diện cố định mà giống một nhân vật bước vào khung cảnh mỗi khi được gọi hoặc khi có điều muốn nói.

**Video minh họa — Bản thử nghiệm Grok Bot ló mặt từ góc màn hình khi di chuột qua.:** [Xem clip (.mp4)](../../docs/assets/videos/grok-bot-guides-designing-grok-bot-with-grok-bot-corner-peek-e2e844ce.mp4)
> Clip demo giao diện cho thấy Grok Bot xuất hiện bằng cách ló ra từ góc màn hình desktop khi người dùng di chuột lại gần, gợi cảm giác như một nhân vật tương tác bước vào khung hình khi được gọi hoặc khi có thông báo.

Phương án thứ ba cho Bot đi theo con trỏ chuột như một người bạn đồng hành, tạo sự kết nối gần gũi hơn với bất cứ việc gì tôi đang làm ở thời điểm đó.

**Video minh họa — Bản thử nghiệm Grok Bot bám theo con trỏ chuột như một trợ lý đồng hành.:** [Xem clip (.mp4)](../../docs/assets/videos/grok-bot-guides-designing-grok-bot-with-grok-bot-cursor-buddy-96bdc164.mp4)
> Clip demo giao diện trình diễn nguyên mẫu Grok Bot di chuyển theo con trỏ chuột trên màn hình như một người bạn đồng hành, giữ kết nối trực tiếp với thao tác hiện tại của người dùng.

Tôi chỉ việc mô tả các hành vi đó cho Experiments, và nó tự tìm cách biến từng phương án thành sản phẩm dùng thử được. Nó giao phần chuyển động nhân vật và hiệu ứng chuyển tiếp cho Motion God, giao các câu hỏi về hành vi trên desktop và cách triển khai kỹ thuật cho Devbot, rồi gom mọi thứ lại thành các nguyên mẫu để tôi trực tiếp trải nghiệm. Tôi có thể tương tác tự nhiên với từng phiên bản suốt cả ngày làm việc để cảm nhận lúc nào nó hữu ích, lúc nào gây xao nhãng, hay ở mức lưng chừng.

Đó là lý do tôi giữ riêng một tác tử cho Experiments. Tôi không cần phải chắc chắn một ý tưởng có hợp lý, khả thi hay có nằm trong lộ trình sản phẩm hay không rồi mới biến nó thành thứ đủ thật để đánh giá. Chẳng có ý tưởng nào trong số này được phát hành y nguyên như lúc thử nghiệm. Nhưng đó không phải mục tiêu chính. Tôi có một ý tưởng, biến ba phiên bản thành hiện thực và rút ra bài học từ từng phiên bản. Bạn hoàn toàn có thể cứ bắt tay vào làm thôi.

## Motion God: làm việc với tài nguyên thật

Trước đây, mảng chuyển động (motion) là khâu tôi thường phải bàn giao ý tưởng cho một chuyên gia trong nhóm. Tôi có thể mô tả hành vi hoặc phác thảo vài khung hình chính (keyframe), nhưng vẫn cần người khác dựng thành bản chạy thật thì tôi mới phản hồi được. Với Motion God, tôi có thể ở lại ngay trong vòng lặp khám phá và chỉ đạo tương tác theo cảm nhận.

Trong một chiến dịch email, tôi muốn làm nguyên mẫu một video quảng bá cho nhân vật Grok Bot. Chuỗi hành động khá cụ thể: Bot xuất hiện, nhận ra cửa sổ ứng dụng rồi nảy vào đúng vị trí.

![Bot xuất hiện, nhận ra cửa sổ ứng dụng rồi nảy vào đúng vị trí](../../docs/assets/images/designing-grok-bot-with-grok-bot__02_grok-bot-guides-designing-grok-bot-with-grok-bot-motion-god-frames-f42d0711.png)

Tôi không muốn tác tử thiết kế vẽ lại nhân vật từ ảnh chụp màn hình hay tạo ra một bản mô phỏng gần đúng. Tôi muốn nó làm việc trên chính tài nguyên đang chạy và chuyển động trong sản phẩm thật. Vì vậy, tôi yêu cầu Motion God dựng một môi trường thử nghiệm (playground) trên localhost xoay quanh tệp đặc tả hoạt ảnh thực tế. Nhờ đó, tôi có thể tự tay chỉnh thời lượng, độ đàn hồi (spring), khoảng cách, tỉ lệ và đường cong chuyển động (easing) ngay khi nó đang chạy.

Nhưng đồng thời, tôi cũng thấy mình đưa ra những phản hồi ngắn mang tính so sánh: “giữ ánh nhìn xuống dưới bên trái lâu hơn chút.” “Nhịp nảy hơi quá đà.” Motion God sửa lại ngay, và tôi có thể xem lại toàn bộ chuỗi chuyển động tức thì.

Cách đó sát với cách tôi thiết kế chuyển động một cách tự nhiên hơn nhiều. Tôi thường không biết chính xác ngay trong đầu một hiệu ứng chuyển tiếp nên kéo dài 280 hay 340 mili-giây trước khi nhìn thấy nó. Nhưng tôi biết cách mô tả nó, và biết ngay khoảnh khắc nó đạt đúng cảm giác hoàn hảo.

Điều thú vị không nằm ở chỗ bot của tôi “đã làm được một đoạn hoạt ảnh”. Điều đáng nói là tôi có thể giao cho nó một tài nguyên sản phẩm thật và tạo ra một môi trường làm việc xung quanh tài nguyên đó. Tôi vừa có thể tinh chỉnh chuyển động trực tiếp bằng các bộ điều khiển chính xác, vừa có thể tiếp tục chỉ đạo Motion God bằng chính ngôn ngữ tự nhiên như khi làm việc với một cộng sự ngoài đời.

**Video minh họa — Video quảng bá nhân vật Grok Bot cho chiến dịch email sau khi tinh chỉnh chuyển động.:** [Xem clip (.mp4)](../../docs/assets/videos/grok-bot-guides-designing-grok-bot-with-grok-bot-updated-email-asset-1d7b6109.mp4)
> Clip demo tài nguyên chuyển động hoàn chỉnh cho chiến dịch email, cho thấy nhân vật Grok Bot xuất hiện, nhận biết cửa sổ ứng dụng rồi nảy vào đúng vị trí sau khi được tinh chỉnh nhịp độ và độ đàn hồi trực tiếp cùng Motion God.

## Figma Bro: gánh vác phần việc lặp lại

Đối với quy trình làm quen ban đầu (onboarding) của Grok Bot, chúng tôi muốn giới thiệu các Bot khởi đầu có thể đảm nhận công việc ngay cho người dùng mới. Chúng tôi đã thu thập ý tưởng trong nội bộ với các vai trò như “bot Chánh văn phòng” (Chief of Staff) hay “Phân loại hộp thư đến” (Inbox Triage). Tôi nhận được danh sách 20 mô tả nhưng vẫn cần ảnh chân dung riêng biệt và các thuộc tính đi kèm cho từng bot. Tôi tạo một component auto-layout mẫu trong Figma rồi giao cho Figma Bro điền nốt toàn bộ phần còn lại.

![Figma Bro điền dữ liệu hàng loạt cho các thẻ bot khởi đầu từ một component mẫu](../../docs/assets/images/designing-grok-bot-with-grok-bot__03_grok-bot-guides-designing-grok-bot-with-grok-bot-figma-starter-bots-f4b010c7.png)

Chúng tôi cũng muốn nắm được người dùng mới đang dùng những công cụ nào để bot đầu tiên của họ được trang bị sẵn ngữ cảnh phù hợp. Tôi dựng sẵn mẫu bố cục (layout template) của trang rồi cử Figma Bro đi tìm đúng các bộ logo/tài nguyên và sắp xếp chúng theo thứ tự mức độ phổ biến khi sử dụng.

![Figma Bro sắp xếp logo các công cụ thường dùng vào bố cục làm quen ban đầu (onboarding)](../../docs/assets/images/designing-grok-bot-with-grok-bot__04_grok-bot-guides-designing-grok-bot-with-grok-bot-figma-tools-2cfc9447.png)

Những việc này không khó về mặt sáng tạo, nhưng lại ngốn rất nhiều sự tập trung dành cho sáng tạo. Đây cũng là chỗ những sai lệch nhỏ rất dễ nhân lên: lấy nhầm biến thể logo, dùng component cũ, kéo ảnh chân dung từ nguồn khác, hay thẻ thứ mười có khoảng cách lệch so với thẻ đầu tiên.

Tôi không muốn Figma Bro ước lượng bằng mắt thường bất kỳ chi tiết nào trong số này. Thông qua Figma MCP, nó có thể kiểm tra trực tiếp tệp thiết kế thực tế và dùng chính xác tọa độ x và y, chiều rộng, chiều cao, khoảng cách, kiểu chữ, màu tô (fill), nét viền (stroke) và cấu trúc component. Nếu đã có sẵn frame hoặc component mẫu, đó chính là nguồn chuẩn duy nhất.

## Giữ vòng lặp thật gọn

Tất cả những điều này không biến thiết kế thành quy trình chỉ chạy một lần là xong. Nó làm cho vòng lặp phản hồi trở nên khép kín và nhanh hơn.

Với các tác tử thiết kế AI, tôi có thể đưa một ý tưởng ra thực tế sớm hơn, phản hồi trên độ hoàn thiện cao hơn và dành nhiều sự chú ý hơn cho khâu đánh giá giữa các phiên bản. Grok Bot không thay thế khả năng phán đoán thẩm mỹ đó. Nó trao cho tôi nhiều cơ hội hơn để vận dụng nó.

Nếu bạn là nhà thiết kế, hãy thử giao cho Grok Bot ý tưởng tiếp theo mà bạn muốn khám phá và xem kết quả nó mang về.
