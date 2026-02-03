from collections import defaultdict

from reports.base import BaseReport


class AverageGDPReport(BaseReport):
    @property
    def headers(self):
        return ["", "country", "gdp"]

    def calculate(self, data):
        gdp_map = {}

        for row in data:
            try:
                country = row['country']
                gdp_val = float(row['gdp'])

                if country not in gdp_map:
                    gdp_map[country] = []

                gdp_map[country].append(gdp_val)

            except (KeyError, ValueError):
                continue

        results = []
        for country, values in gdp_map.items():
            avg_gdp = sum(values) / len(values)
            results.append([country, avg_gdp])

        results.sort(key=lambda x: x[1], reverse=True)

        return [[i + 1, res[0], f"{res[1]:.2f}"] for i, res in enumerate(results)]
