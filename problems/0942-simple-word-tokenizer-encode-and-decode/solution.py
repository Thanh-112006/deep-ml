import re

def encode(text, vocab):
    # 1. Tách chuỗi theo đúng pattern đề bài yêu cầu
    raw_tokens = re.split(r'([,.:;?_!"()\']|--|\s)', text)

    # 2. Xóa khoảng trắng thừa và loại bỏ phần tử rỗng
    tokens = [token.strip() for token in raw_tokens if token.strip()]

    # 3. Đổi từng token chữ sang số ID tương ứng trong vocab
    return [vocab[token] for token in tokens]

def decode(ids, vocab):
    # 1. Đảo ngược từ điển vocab: từ {token: id} thành {id: token}
    int_to_str = {token_id: token for token, token_id in vocab.items()}

    # 2. Chuyển từng ID về lại chữ và ghép với nhau bằng dấu cách
    text = " ".join(int_to_str[i] for i in ids)

    # 3. Xóa khoảng trắng đứng ngay trước các dấu câu bằng re.sub
    text = re.sub(r'\s+([,.?!"()\'])', r'\1', text)
    return text