package deadlock;

public class UnsafeDeadlockExperiment {
    public static void main(String[] args) throws InterruptedException {
        Playlist first = new Playlist(1, 10);
        Playlist second = new Playlist(2, 10);

        System.out.println("Запуск перенесення треків без єдиного порядку захоплення моніторів...");

        Thread t1 = new Thread(() -> Playlist.transferTrackUnsafe(first, second), "Transfer-1-to-2");
        Thread t2 = new Thread(() -> Playlist.transferTrackUnsafe(second, first), "Transfer-2-to-1");

        t1.start();
        t2.start();

        t1.join();
        t2.join();

        System.out.println("Завершено. Плейлист " + first.getId() + ": " + first.getTracks()
                + " треків, Плейлист " + second.getId() + ": " + second.getTracks() + " треків");
    }
}
