package deadlock;

public class Playlist {
    private final int id;
    private int tracks;

    public Playlist(int id, int tracks) {
        this.id = id;
        this.tracks = tracks;
    }

    public int getId() {
        return id;
    }

    public int getTracks() {
        return tracks;
    }

    public static void transferTrack(Playlist from, Playlist to) {
        Playlist first = from.id < to.id ? from : to;
        Playlist second = from.id < to.id ? to : from;
        synchronized (first) {
            try {
                Thread.sleep(50);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
            synchronized (second) {
                from.tracks--;
                to.tracks++;
            }
        }
    }
}
