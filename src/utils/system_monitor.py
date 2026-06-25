import psutil


class SystemMonitor:

    @staticmethod
    def memory():

        return round(
            psutil.Process().memory_info().rss
            / 1024 / 1024,
            2
        )

    @staticmethod
    def cpu():

        return psutil.cpu_percent()