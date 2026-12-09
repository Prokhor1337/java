package race;

public class UnsafeEpisodeViewCounter {
    private int views;

    public void add() {
        views++;
    }

    public int getViews() {
        return views;
    }
}
