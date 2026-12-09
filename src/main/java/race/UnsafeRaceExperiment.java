package race;

public class UnsafeRaceExperiment {
    private static final int THREAD_COUNT = 4;
    private static final int INCREMENTS_PER_THREAD = 100_000;

    public static void main(String[] args) throws InterruptedException {
        UnsafeEpisodeViewCounter counter = new UnsafeEpisodeViewCounter();
        Thread[] threads = new Thread[THREAD_COUNT];

        for (int i = 0; i < THREAD_COUNT; i++) {
            threads[i] = new Thread(() -> {
                for (int j = 0; j < INCREMENTS_PER_THREAD; j++) {
                    counter.add();
                }
            });
            threads[i].start();
        }

        for (Thread thread : threads) {
            thread.join();
        }

        int expected = THREAD_COUNT * INCREMENTS_PER_THREAD;
        System.out.println("Отримано: " + counter.getViews() + " / Очікувано: " + expected);
    }
}
