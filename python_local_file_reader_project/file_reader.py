import json
from record import Record  # 从 record.py 中导入 Record 类


class Filereader:
    """文件读取器父类：规定子类必须实现 data_reader 方法。"""

    def data_reader(self) -> list[Record]:
        pass


class Text_Filereader(Filereader):
    """读取普通文本文件，每一行用英文逗号分隔。"""

    def __init__(self, path):
        self.path = path

    def data_reader(self) -> list[Record]:
        record_list = []  # 创建列表，用来存储 Record 对象
        with open(self.path, "r", encoding="utf-8") as f:
            for line in f.readlines():
                line = line.strip()  # 去掉每行末尾的换行符
                if not line:
                    continue
                line_list = line.split(",")
                record = Record(line_list[0], line_list[1], line_list[2], line_list[3])
                record_list.append(record)
        return record_list


class Json_Filereader(Filereader):
    """读取 JSON 文本文件，每一行是一个 JSON 对象。"""

    def __init__(self, path):
        self.path = path

    def data_reader(self) -> list[Record]:
        record_list = []  # 创建列表，用来存储 Record 对象
        with open(self.path, "r", encoding="utf-8") as f:
            for line in f.readlines():
                line = line.strip()
                if not line:
                    continue
                line_dict = json.loads(line)  # 将 JSON 格式字符串转换为字典
                record = Record(
                    line_dict["date"],
                    line_dict["data"],
                    line_dict["num"],
                    line_dict["loc"],
                )
                record_list.append(record)
        return record_list


if __name__ == "__main__":
    # 为了方便在 GitHub 下载后直接运行，这里使用当前文件夹下的示例数据文件。
    text_reader = Text_Filereader("data.txt")
    records = text_reader.data_reader()
    for record in records:
        print(record.date, record.data, record.num, record.loc)

    print(" ")

    json_reader = Json_Filereader("data.json.txt")
    records = json_reader.data_reader()
    for record in records:
        print(record.date, record.data, record.num, record.loc)
