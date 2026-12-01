package model;

public class TitleOnlyEquals {
    private final int id;
    private final String name;
    private final int year;

    public TitleOnlyEquals(int id, String name, int year) {
        this.id = id;
        this.name = name;
        this.year = year;
    }

    @Override
    public boolean equals(Object o) {
        if (this == o) {
            return true;
        }
        if (!(o instanceof TitleOnlyEquals that)) {
            return false;
        }
        return id == that.id;
    }

    @Override
    public String toString() {
        return "TitleOnlyEquals{id=" + id + ", name='" + name + "', year=" + year + "}";
    }
}
