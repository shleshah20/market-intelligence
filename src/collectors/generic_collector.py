from src.collectors.generic_collector import GenericCollector

collector = GenericCollector()

try:
    collector.open("https://example.com")

    collector.scroll(2)

    data = collector.parse_cards("body")

    print(data)

finally:
    collector.close()