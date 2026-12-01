package storage;

import model.Keyed;

import java.util.ArrayList;
import java.util.Collection;
import java.util.Collections;
import java.util.Comparator;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

public class RecordStorage<K, T extends Keyed<K>> implements Iterable<T> {
    private final Map<K, T> records = new LinkedHashMap<>();

    public boolean save(T item) {
        if (item == null || item.getKey() == null) {
            throw new IllegalArgumentException("Запис і його ключ не можуть бути null");
        }
        boolean replaced = records.containsKey(item.getKey());
        records.put(item.getKey(), item);
        return replaced;
    }

    public T findByKey(K key) {
        if (key == null) {
            return null;
        }
        return records.get(key);
    }

    public int size() {
        return records.size();
    }

    public Collection<T> getAll() {
        return Collections.unmodifiableCollection(records.values());
    }

    public List<T> getSorted(Comparator<? super T> comparator) {
        if (comparator == null) {
            throw new IllegalArgumentException("Компаратор не може бути null");
        }
        List<T> sorted = new ArrayList<>(records.values());
        sorted.sort(comparator);
        return Collections.unmodifiableList(sorted);
    }

    @Override
    public Iterator<T> iterator() {
        return Collections.unmodifiableCollection(records.values()).iterator();
    }
}
