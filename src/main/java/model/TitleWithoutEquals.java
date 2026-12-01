package model;

public class TitleWithoutEquals {
    private final int id;
    private final String name;
    private final int year;

    public TitleWithoutEquals(int id, String name, int year) {
        this.id = id;
        this.name = name;
        this.year = year;
    }

    @Override
    public String toString() {
        return "TitleWithoutEquals{id=" + id + ", name='" + name + "', year=" + year + "}";
    }
}
