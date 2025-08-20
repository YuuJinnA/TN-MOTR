import torch


def save_structure(nested_dict, parent_key=''):
    """
    递归遍历嵌套字典，并保存其目录结构。

    :param nested_dict: 嵌套的字典，其中的数据全是tensor类型
    :param parent_key: 当前字典的父键（用于构建路径）
    :return: 保存结构的字典
    """
    structure_dict = {}
    for key, value in nested_dict.items():
        current_key = f"{parent_key}.{key}" if parent_key else key
        if isinstance(value, dict):
            # 递归处理嵌套的字典
            structure_dict[current_key] = save_structure(value, current_key)
        else:
            # 对于tensor类型，只记录键，不记录值
            structure_dict[current_key] = None
    return structure_dict


def save(data: dict):
    structure = save_structure(data)
    # 将结构写入YAML文件
    import pprint
    print('===============================================================')
    pprint.pprint(structure)
    print('===============================================================')
    assert 1 == 2
