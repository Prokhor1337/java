package comparator;

import model.Title;

import java.util.Comparator;

public class TitleByYearComparator implements Comparator<Title> {

    @Override
    public int compare(Title first, Title second) {
        return Integer.compare(first.getYear(), second.getYear());
    }
}
