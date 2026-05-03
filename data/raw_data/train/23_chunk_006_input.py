class RandomListNode:
    def __init__(self, value=0, next_node=None, random_node=None):
        self.val = value
        self.next = next_node
        self.random = random_node


def build_random_list(raw_nodes):
    head = RandomListNode(value=raw_nodes[0][0], random_node=raw_nodes[0][1])
    current = head
    for value, random_index in raw_nodes[1:]:
        current.next = RandomListNode(value=value, random_node=random_index)
        current = current.next
    return head


def print_random_list(head):
    current = head
    while current:
        print(f'current val and random = {(current.val, current.random)}')
        current = current.next


def copy_random_list(head):
    if head is None:
        return None

    node_map = {}
    current = head
    while current:
        node_map[current] = RandomListNode(current.val)
        current = current.next

    current = head
    while current:
        copied_node = node_map[current]
        copied_node.next = node_map.get(current.next)
        copied_node.random = node_map.get(current.random)
        current = current.next

    return node_map[head]


raw_nodes = [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]]
head = build_random_list(raw_nodes)
print_random_list(head)
cloned_head = copy_random_list(head)
