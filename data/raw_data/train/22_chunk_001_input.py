import heapq


def push_min_heap(heap, value):
    heap.append(value)
    child_index = len(heap) - 1
    while child_index > 0:
        parent_index = (child_index - 1) // 2
        if heap[child_index] >= heap[parent_index]:
            break
        heap[parent_index], heap[child_index] = heap[child_index], heap[parent_index]
        child_index = parent_index


def push_max_heap(heap, value):
    heap.append(value)
    child_index = len(heap) - 1
    while child_index > 0:
        parent_index = (child_index - 1) // 2
        if heap[child_index] <= heap[parent_index]:
            break
        heap[parent_index], heap[child_index] = heap[child_index], heap[parent_index]
        child_index = parent_index


def pop_min_heap(heap):
    heap[0], heap[-1] = heap[-1], heap[0]
    heap.pop()
    current_index = 0

    while 2 * current_index + 1 < len(heap):
        left_child = 2 * current_index + 1
        right_child = 2 * current_index + 2
        smaller_child = left_child
        if right_child < len(heap) and heap[right_child] < heap[left_child]:
            smaller_child = right_child

        if heap[current_index] <= heap[smaller_child]:
            break
        heap[current_index], heap[smaller_child] = heap[smaller_child], heap[current_index]
        current_index = smaller_child


values = [5, 3, 8, 1, 4]
min_heap = []
max_heap = []
for value in values:
    push_min_heap(min_heap, value)
    push_max_heap(max_heap, value)
print(min_heap)
print(max_heap)

negative_heap = []
for value in values:
    heapq.heappush(negative_heap, -value)
print(negative_heap)

sample_heap = [1, 3, 2, 5, 4]
pop_min_heap(sample_heap)
print(sample_heap)
