class ReportService:
    @staticmethod
    def list_titles(books):
        return [b["title"] for b in books]

    @staticmethod
    def count_per_author(books):
        return {b["author"]: 0 for b in books}
