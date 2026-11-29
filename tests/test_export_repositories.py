import pytest

from contributions_graph import ExportRepositories
from contributions_graph.repositories import ExportRepository


class TestExportRepositories:
    def _assert_repository_data(self, repository, repository_data):
        assert repository.name == repository_data['name']
        assert repository.path == repository_data['path']
        assert repository.branch == repository_data['branch']
        assert repository.author == repository_data['author']

    def test_export_repositories_case_1(self, export_repositories_data):
        export_repositories = ExportRepositories()
        assert export_repositories._repositories == []
        assert export_repositories._position == 0
        assert export_repositories._max_position == 0

        export_repositories.add(**export_repositories_data[0])
        assert len(export_repositories._repositories) == 1
        self._assert_repository_data(export_repositories._repositories[0], export_repositories_data[0])

        assert export_repositories._position == 0
        assert export_repositories._max_position == 1

        export_repositories.add(**export_repositories_data[1])
        assert len(export_repositories._repositories) == 2
        self._assert_repository_data(export_repositories._repositories[0], export_repositories_data[0])
        self._assert_repository_data(export_repositories._repositories[1], export_repositories_data[1])
        assert export_repositories._position == 0
        assert export_repositories._max_position == 2

        export_repositories.add(**export_repositories_data[2])
        assert len(export_repositories._repositories) == 3
        self._assert_repository_data(export_repositories._repositories[0], export_repositories_data[0])
        self._assert_repository_data(export_repositories._repositories[1], export_repositories_data[1])
        self._assert_repository_data(export_repositories._repositories[2], export_repositories_data[2])
        assert export_repositories._position == 0
        assert export_repositories._max_position == 3

    def test_export_repositories_case_2(self, export_repositories_data):
        export_repositories = ExportRepositories()
        assert export_repositories._repositories == []
        assert export_repositories._position == 0
        assert export_repositories._max_position == 0

        export_repositories.add(**export_repositories_data[0])
        export_repositories.add(**export_repositories_data[1])
        export_repositories.add(**export_repositories_data[2])
        assert len(export_repositories._repositories) == 3
        self._assert_repository_data(export_repositories._repositories[0], export_repositories_data[0])
        self._assert_repository_data(export_repositories._repositories[1], export_repositories_data[1])
        self._assert_repository_data(export_repositories._repositories[2], export_repositories_data[2])
        assert export_repositories._position == 0
        assert export_repositories._max_position == 3

        next(export_repositories)
        assert len(export_repositories._repositories) == 3
        self._assert_repository_data(export_repositories._repositories[0], export_repositories_data[0])
        self._assert_repository_data(export_repositories._repositories[1], export_repositories_data[1])
        self._assert_repository_data(export_repositories._repositories[2], export_repositories_data[2])
        assert export_repositories._position == 1
        assert export_repositories._max_position == 3

        next(export_repositories)
        assert len(export_repositories._repositories) == 3
        self._assert_repository_data(export_repositories._repositories[0], export_repositories_data[0])
        self._assert_repository_data(export_repositories._repositories[1], export_repositories_data[1])
        self._assert_repository_data(export_repositories._repositories[2], export_repositories_data[2])
        assert export_repositories._position == 2
        assert export_repositories._max_position == 3

        next(export_repositories)
        assert len(export_repositories._repositories) == 3
        self._assert_repository_data(export_repositories._repositories[0], export_repositories_data[0])
        self._assert_repository_data(export_repositories._repositories[1], export_repositories_data[1])
        self._assert_repository_data(export_repositories._repositories[2], export_repositories_data[2])
        assert export_repositories._position == 3
        assert export_repositories._max_position == 3

        with pytest.raises(StopIteration):
            next(export_repositories)

    def test_export_repositories_case_3(self, export_repositories_data):
        export_repositories = ExportRepositories()
        assert export_repositories._repositories == []
        assert export_repositories._position == 0
        assert export_repositories._max_position == 0

        export_repositories.add(**export_repositories_data[0])
        export_repositories.add(**export_repositories_data[1])
        export_repositories.add(**export_repositories_data[2])
        assert len(export_repositories._repositories) == 3
        self._assert_repository_data(export_repositories._repositories[0], export_repositories_data[0])
        self._assert_repository_data(export_repositories._repositories[1], export_repositories_data[1])
        self._assert_repository_data(export_repositories._repositories[2], export_repositories_data[2])
        assert export_repositories._position == 0
        assert export_repositories._max_position == 3

        export_repositories_values = [repo for repo in export_repositories]
        assert len(export_repositories_values) == 3
        self._assert_repository_data(export_repositories_values[0], export_repositories_data[0])
        self._assert_repository_data(export_repositories_values[1], export_repositories_data[1])
        self._assert_repository_data(export_repositories_values[2], export_repositories_data[2])

        assert len(export_repositories._repositories) == 3
        self._assert_repository_data(export_repositories._repositories[0], export_repositories_data[0])
        self._assert_repository_data(export_repositories._repositories[1], export_repositories_data[1])
        self._assert_repository_data(export_repositories._repositories[2], export_repositories_data[2])
        assert export_repositories._position == 3
        assert export_repositories._max_position == 3

        with pytest.raises(StopIteration):
            next(export_repositories)
