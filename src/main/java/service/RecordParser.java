package service;

import exception.InvalidRecordException;

public interface RecordParser<T> {
    T parse(String line) throws InvalidRecordException;
}
