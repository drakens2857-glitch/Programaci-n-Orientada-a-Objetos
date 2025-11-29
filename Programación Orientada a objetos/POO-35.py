import sys
import gc
from collections import defaultdict

class MemoryMonitor:
    def __init__(self):
        self.snapshots = []

    def take_snapshot(self, label=""):
        snapshot = {
            'label': label,
            'objects_by_type': defaultdict(int),
            'total_objects': 0,
            'memory_usage': 0
        }
        for obj in gc.get_objects():
            obj_type = type(obj).__name__
            snapshot['objects_by_type'][obj_type] += 1
            snapshot['total_objects'] += 1
            try:
                snapshot['memory_usage'] += sys.getsizeof(obj)
            except:
                pass
        self.snapshots.append(snapshot)
        return len(self.snapshots) - 1

    def compare_snapshots(self, snapshot1_idx, snapshot2_idx):
        s1 = self.snapshots[snapshot1_idx]
        s2 = self.snapshots[snapshot2_idx]
        print(f"\n=== COMPARACIÓN DE MEMORIA ===")
        print(f"Desde: {s1['label']} hasta: {s2['label']}")
        print(f"Objetos totales: {s1['total_objects']} → {s2['total_objects']} "
              f"({s2['total_objects'] - s1['total_objects']:+d})")
        print(f"Memoria total: {s1['memory_usage']} → {s2['memory_usage']} "
              f"({s2['memory_usage'] - s1['memory_usage']:+d} bytes)")
        print("\nCambios por tipo:")
        all_types = set(s1['objects_by_type'].keys()) | set(s2['objects_by_type'].keys())
        for obj_type in sorted(all_types):
            count1 = s1['objects_by_type'][obj_type]
            count2 = s2['objects_by_type'][obj_type]
            diff = count2 - count1
            if diff != 0:
                print(f" {obj_type}: {count1} → {count2} ({diff:+d})")


monitor = MemoryMonitor()
idx1 = monitor.take_snapshot("Inicio")

class TestObject:
    def __init__(self, data):
        self.data = data
        self.extra = list(range(100))

objetos = [TestObject(f"data_{i}") for i in range(1000)]
idx2 = monitor.take_snapshot