package race;

public class EpisodeViewCounter {
    private int views;

    public synchronized void add() {
        views++;
    }

    public int getViews() {
        return views;
    }
}
