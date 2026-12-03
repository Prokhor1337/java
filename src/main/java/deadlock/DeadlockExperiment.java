package deadlock;

public class DeadlockExperiment {
    public static void main(String[] args) throws InterruptedException {
        Playlist first = new Playlist(1, 10);
        Playlist second = new Playlist(2, 10);

        System.out.println("Запуск перенесення треків...");

        Thread t1 = new Thread(() -> Playlist.transferTrack(first, second), "Transfer-1-to-2");
        Thread t2 = new Thread(() -> Playlist.transferTrack(second, first), "Transfer-2-to-1");

        t1.start();
        t2.start();

        t1.join();
        t2.join();

        System.out.println("Завершено. Плейлист " + first.getId() + ": " + first.getTracks()
                + " треків, Плейлист " + second.getId() + ": " + second.getTracks() + " треків");
    }
}
