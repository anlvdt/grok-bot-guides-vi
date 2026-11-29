# Mẫu bot (Template) cho Grok Bot

> Mẫu bot (template) chia sẻ một bot dưới dạng công thức, không phải bản sao y hệt. Những gì được đóng gói, cách xuất bản một mẫu và cách cài đặt mẫu của người khác.

- **Chuyên mục:** Bắt đầu nhanh
- **Ngày đăng:** 08/09/2026
- **Tác giả:** Matt Palmer
- **Nguồn gốc:** https://x.ai/bot/guides/templates-for-grok-bot
- **Bản chuyển ngữ tiếng Việt:** [Lê Ẩn](../CREDITS.md)

---

![Mẫu bot (Template) cho Grok Bot](../../docs/assets/images/templates-for-grok-bot__01_grok-bot-guides-templates-for-grok-bot-hero-71ea0009.jpg)

Các mẫu bot (template) của Grok Bot là cách phổ biến rộng rãi đầu tiên để chia sẻ công việc tri thức.

Một mẫu bot (template) là tập hợp các skill, bộ nhớ và plugin. Template cho phép bạn chia sẻ các bot của mình với người khác và sử dụng những bot do người khác tạo ra ngay trong ứng dụng của bạn.

Tôi có quay lại một [video hướng dẫn](https://x.com/mattyp/status/2093379758306504935) nếu bạn muốn xem Templates hoạt động trong thực tế.

## Kiến thức cơ bản về mẫu bot (template)

Template tạo ra một bản thiết kế để người dùng khác có thể khởi chạy một bản sao bot của bạn.

Điều đó có nghĩa là họ không nhận được một bản nhân bản một-đối-một giống hệt bot của bạn, nên các thông tin nhạy cảm như code tùy chỉnh và script sẽ không được đưa vào trong template.

Khi bạn tạo một template, bạn đang tạo một bản sao gồm các chỉ dẫn của bot, bộ nhớ và skill liên quan, cùng các plugin cụ thể.

## Hãy nghĩ đó là công thức nấu ăn, không phải món ăn thành phẩm

Bạn có thể hình dung template giống như một công thức nấu ăn hơn là một món ăn hoàn chỉnh.

Nếu tôi đưa cho bạn một công thức, bạn sẽ dùng nó để nấu ra phiên bản món ăn của riêng mình. Món ăn của bạn sẽ trông khác với món tôi đã làm từ công thức gốc.

Điều này áp dụng thế nào cho template của Grok Bot? Bot sẽ tự đóng gói một bản sao của chính nó chứa toàn bộ plugin, chỉ dẫn và bộ nhớ mà bạn đã tạo. Đó chính là công thức đứng sau con bot thực tế mà bạn đang vận hành.

Vì vậy khi chia sẻ template của mình, tôi đang tạo ra một bản thiết kế bot mà những người khác có thể dùng lại.

## Cách chia sẻ một mẫu bot (template)

Để bắt đầu, tôi có bot [loops](https://x.ai/bot/Ub3T7usX-c6yRQibQq83P) của mình. Tôi dùng bot này để viết phần mềm tại SpaceX.

Trong phần cài đặt có nút **Share as Template** ở góc dưới bên phải.

![Nút Share as Template trong phần cài đặt bot](../../docs/assets/images/templates-for-grok-bot__02_grok-bot-guides-templates-for-grok-bot-share-73035697.jpg)

Nếu tôi nhấp vào nút đó, bot sẽ tự đóng gói và sẵn sàng để bạn chia sẻ thông qua một đường dẫn được tạo ra.

Lưu ý là khi bạn bấm nút này, chưa có gì được công khai ngay đâu. Việc nhấp nút **Share as Template** sẽ không biến bot của bạn thành công khai. Template là một phiên bản ẩn danh, riêng tư của bot mà bạn định chia sẻ. Ở bước tiếp theo, bạn sẽ được chọn chia sẻ riêng trong nhóm của mình hoặc tạo một đường dẫn công khai.

## Bên trong một mẫu bot (template) của Grok Bot có gì

Khi tôi tạo template cho bot loops, nó đã đọc qua các bộ nhớ, skill, routine (tác vụ định kỳ) và plugin.

Routine (tác vụ định kỳ) chính là các trình kích hoạt mà bạn thiết lập cho bot, chẳng hạn như tần suất bot tự động chạy.

Bot giữ lại các bộ nhớ và plugin phù hợp, nhưng loại bỏ những bộ nhớ cá nhân hoặc nội bộ. Theo mặc định, bot của bạn sẽ tự loại trừ những thông tin mang tính cá nhân hoặc đặc thù của riêng bạn mà không phù hợp với định dạng template.

![Các bộ nhớ và plugin được đưa vào template](../../docs/assets/images/templates-for-grok-bot__03_grok-bot-guides-templates-for-grok-bot-included-b6da363f.jpg)

Nếu nhấp vào **View Details**, bạn có thể xem chính xác những gì được đưa vào template. Trong đó có một số ngữ cảnh và bộ nhớ đi kèm với các tích hợp. Tôi sử dụng pstack (cảm ơn [Lauren](https://x.com/poteto)) và GitHub cho bot này, vốn cũng gắn kết chặt chẽ với tích hợp Cursor.

![Chi tiết template, bao gồm pstack, GitHub và Cursor](../../docs/assets/images/templates-for-grok-bot__04_grok-bot-guides-templates-for-grok-bot-details-cf6a0192.jpg)

Template này lúc đó vẫn chưa công khai. Chúng ta có thể chọn phát hành công khai cho mọi người hoặc chỉ riêng cho nhóm của mình.

Vì bot này rất đặc thù cho việc lập trình tại SpaceX và tôi muốn chia sẻ nội bộ, nên tôi có thể chọn **Team**.

Nhấp vào **Publish** sẽ đưa template đó lên hệ thống và bạn sẽ nhận được một đường dẫn.

![Xuất bản một template cho nhóm](../../docs/assets/images/templates-for-grok-bot__05_grok-bot-guides-templates-for-grok-bot-team-6ebb824c.jpg)

Từ đó, ta có thể bấm **Copy Link**, và khi mở đường dẫn đó lên sẽ đi tới trang template nơi những người dùng khác có thể thêm template này vào Grok Bot.

![Sao chép đường dẫn template](../../docs/assets/images/templates-for-grok-bot__06_grok-bot-guides-templates-for-grok-bot-copy-link-c5f78b8c.jpg)

## Thêm mẫu bot (template) vào Grok Bot

Vậy nếu bạn muốn cài đặt một template từ người khác thì sao?

![Nút Add to Grok Bot trên trang template](../../docs/assets/images/templates-for-grok-bot__07_grok-bot-guides-templates-for-grok-bot-add-026b4842.jpg)

Nếu bấm **Add to Grok Bot**, chúng ta sẽ mở đường dẫn đó trong bot của mình và xem trước template.

Lúc này tôi thấy được ngữ cảnh và các tích hợp đi kèm với bot. Tôi có thể kiểm tra để chắc chắn đây đúng là những gì mình kỳ vọng rồi bấm **Add Bot**.

![Kiểm tra lại template trước khi thêm bot](../../docs/assets/images/templates-for-grok-bot__08_grok-bot-guides-templates-for-grok-bot-add-bot-8487e89e.jpg)

Bây giờ chúng ta đã có một bản sao bot mới hoàn toàn tách biệt.

Hãy nhớ rằng, bot chỉ lấy công thức và tự tạo ra phiên bản món ăn của riêng nó. Điều này nghĩa là bạn vẫn có thể phải làm thêm vài bước thiết lập. Nếu trong bot gốc có các plugin đi kèm, bot mới của bạn sẽ cần cài đặt lại những plugin đó, nhưng danh sách plugin đã được đính kèm sẵn.

Nếu có các plugin không tiêu chuẩn như MCP server hoặc các script hay đoạn code khác, những thứ đó cũng không được gói kèm trong bot template. Bạn phải tự tái sử dụng chúng hoặc đảm bảo có cách đưa phần code đó sang cho bot mới.

Đối với những template phức tạp hơn, bạn có thể dặn bot mã hóa sẵn phần hướng dẫn thiết lập.

Hãy nghĩ kỹ xem người dùng sẽ cần chính xác những gì để tái tạo lại luồng làm việc của bạn. Điều này đặc biệt quan trọng với các template và bot cần API key hoặc MCP server tùy chỉnh.

Nếu bạn đang xây dựng những quy trình làm việc thực sự phức tạp, rất đáng để cân nhắc cách yêu cầu bot làm cho bước thiết lập của người dùng cuối trở nên đơn giản nhất có thể.

## Mẫu bot (template) Grok Bot: những điều bạn cần biết

1. **Template giống công thức nấu ăn hơn là món ăn thành phẩm:** Hãy coi template như một bản thiết kế cho bot của bạn. Sau đó bot sẽ tự tạo ra phiên bản riêng mà không mang theo thông tin cá nhân.
2. **Template bao gồm các thành phần quan trọng của quy trình làm việc:** Các plugin chính chủ (first-party) và skill sẽ được đưa vào template của bạn.
3. **Template không chứa thông tin bí mật:** Template sẽ không chia sẻ bất kỳ skill cá nhân, skill riêng tư hay thông tin riêng tư nào.
4. **Template có các tùy chọn chia sẻ:** Chúng có thể được chia sẻ công khai hoặc chỉ trong nội bộ nhóm của bạn.
5. **Template có thể cài đặt qua một đường dẫn duy nhất:** Chỉ cần một cú nhấp chuột là có thể bắt đầu ngay.
6. **Bạn sẽ bắt gặp rất nhiều template trên mạng:** Hãy đánh giá các template giống như cách bạn đánh giá skill hay phần mềm.
7. **Hãy hết sức cẩn trọng với những gì bạn cài vào bot của mình:** Hãy xem phần chi tiết, đọc kỹ ngữ cảnh và các tích hợp, đồng thời đảm bảo mọi thứ trong template đúng như kỳ vọng của bạn trước khi cài đặt.
