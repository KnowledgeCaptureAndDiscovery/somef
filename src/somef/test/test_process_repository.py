import io
import os
import tempfile
import unittest
import json
import zipfile
from pathlib import Path
from unittest.mock import MagicMock, patch, call, mock_open
from ..parser import pom_xml_parser
from .. import process_repository, process_files, somef_cli, configuration
from ..utils import constants
from ..process_results import Result


test_data_repositories = str(Path(__file__).parent / "test_data" / "repositories") + os.path.sep
test_data_path = str(Path(__file__).parent / "test_data") + os.path.sep

class TestProcessRepository(unittest.TestCase):

    def test_issue_171(self):
        """Test designed to check if contributors are detected"""
        res = Result()
        text, res = process_files.process_repository_files(test_data_repositories + "rdflib-6.0.2", res,
                                                                   constants.RepositoryType.LOCAL)
        assert len(res.results[constants.CAT_CONTRIBUTORS]) > 0

    def test_issue_209(self):
        """Test designed to check if sh scripts are detected"""
        github_data = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories + "rdflib-6.0.2", github_data,
                                                                   constants.RepositoryType.LOCAL)
        assert len(github_data.results[constants.CAT_HAS_SCRIPT_FILE]) > 0

    def test_issue_211(self):
        """Test designed to check if contributor guidelines are detected"""
        github_data = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories + "probot-12.1.1", github_data,
                                                                   constants.RepositoryType.LOCAL)
        assert len(github_data.results[constants.CAT_CONTRIBUTING_GUIDELINES]) > 0 and (
                'license' in github_data.results.keys())

    def test_coc(self):
        """Test designed to check if code of conduct is detected"""
        github_data = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories + "wav2letter", github_data,
                                                                   constants.RepositoryType.LOCAL)
        assert len(github_data.results[constants.CAT_COC]) > 0

    def test_install(self):
        """Test designed to check if installation instructions are detected"""
        github_data = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories + "wav2letter", github_data,
                                                                   constants.RepositoryType.LOCAL)
        assert len(github_data.results[constants.CAT_INSTALLATION]) > 0

    def test_issue_218(self):
        """Test designed to check if citation files (.cff) are detected"""
        github_data = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories + "captum", github_data,
                                                                   constants.RepositoryType.LOCAL)
        assert len(github_data.results[constants.CAT_CITATION]) > 0

    def test_issue_285(self):
        """Test designed to test repositories with no license (somef should not break)"""
        github_data = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories +
                                                                   "repos-oeg/cogito-kgg-module", github_data,
                                                                   constants.RepositoryType.LOCAL)
        assert 'license' not in github_data.results

    def test_issue_361(self):
        """Test designed to check if multiple readme combinations are detected"""
        github_data = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories +
                                                                   "rdflib-6.0.2", github_data,
                                                                   constants.RepositoryType.LOCAL)
        assert len(text) > 0

    def test_issue_389(self):
        """Test designed to check if Dockerfiles are detected"""
        github_data = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories +
                                                                   "wot-hive", github_data,
                                                                   constants.RepositoryType.LOCAL)
        assert len(github_data.results[constants.CAT_HAS_BUILD_FILE]) > 0

    @unittest.skipIf(os.getenv("CI") == "true", "Skipped in CI because it is already verified locally")
    def test_issue_no_readme(self):
        """Test designed to check if repositories with no readme are detected"""
        try:
            github_data, owner, repo, def_br, project_path = process_repository.load_online_repository_metadata(Result(),
                "https://github.com/oeg-upm/OpenRefineExtension_Transformation")
            assert constants.CAT_CODE_REPOSITORY in github_data.results.keys()
        except process_repository.InsufficientTokenPermissions:
            raise unittest.SkipTest("Insufficient token permissions. Run `somef configure` (without -a) to set a token with proper scopes.")

    def test_issue_268(self):
        """Test designed to check if license is properly captured"""
        res = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories +
                                                                   "probot-12.1.1", res,
                                                                   constants.RepositoryType.LOCAL)
        assert len(github_data.results[constants.CAT_LICENSE]) > 0

    # Commenting this issue: this repo does no longer have an ACK file
    # def test_issue_210(self):
    #     from somef import cli
    #     cli.run_cli(threshold=0.8,
    #                 ignore_classifiers=False,
    #                 repo_url="https://github.com/tensorflow/tensorflow/tree/v2.6.0",
    #                 doc_src=None,
    #                 in_file=None,
    #                 output=None,
    #                 graph_out=None,
    #                 graph_format="turtle",
    #                 codemeta_out="test-tensorflow-2.6.0.json-ld",
    #                 pretty=True,
    #                 missing=False)
    #     text_file = open("test-tensorflow-2.6.0.json-ld", "r")
    #     data = text_file.read()
    #     text_file.close()
    #     assert data.find("\"acknowledgments\":") >= 0

    def test_issue_286(self):
        """Test designed to check if gitlab repositories are properly parsed"""
        gitlab_data, owner, name, def_br, project_path, project_id = process_repository.load_gitlab_repository_metadata(Result(),
            "https://gitlab.com/gitlab-org/ci-sample-projects/platform-team",)
        # print(gitlab_data.results)
        assert len(gitlab_data.results[constants.CAT_DOWNLOAD_URL]) > 0

    def test_issue_285_2(self):
        """Test designed to check if the tool is robust against repositories with empty license """
        github_data = Result()
        readme_text, github_data = process_files.process_repository_files(test_data_repositories + "RDFChess",
                                                                                  github_data,
                                                                                  constants.RepositoryType.LOCAL)
        assert 'license' not in github_data.results

    @unittest.skipIf(os.getenv("CI") == "true", "Skipped in CI because it is already verified locally")
    def test_no_repository_metadata(self):
        """Test designed to assess repositories with no releases"""
        try:
            github_data, owner, repo_name, default_branch, project_path = process_repository.load_online_repository_metadata(Result(),
                "https://github.com/oeg-upm/delta-ontology")
            assert constants.CAT_RELEASES not in github_data.results.keys()
        except process_repository.InsufficientTokenPermissions:
            raise unittest.SkipTest("Insufficient token permissions. Run `somef configure` (without -a) to set a token with proper scopes.")

    @unittest.skipIf(os.getenv("CI") == "true", "Skipped in CI because it is already verified locally")
    def test_issue_284_issue_272(self):
        """Test designed to check if there are errors detecting title or stargazers"""
        try:
            github_data, owner, repo_name, default_br, project_path = process_repository.\
                load_online_repository_metadata(Result(), "https://github.com/3b1b/manim")
            
            result_keys = github_data.results.keys()
            assert ((constants.CAT_STARS in result_keys) and (constants.CAT_FULL_TITLE not in result_keys))
        except process_repository.InsufficientTokenPermissions:
            raise unittest.SkipTest("Insufficient token permissions. Run `somef configure` (without -a) to set a token with proper scopes.")

    @unittest.skipIf(os.getenv("CI") == "true", "Skipped in CI because it is already verified locally")
    def test_feature_462(self):
        """Test designed to process a repo and keep the results in disk"""
        with tempfile.TemporaryDirectory() as tmp_folder:
            try:
                somef_cli.cli_get_data(0.8, ignore_classifiers=False,
                                   repo_url="https://github.com/KnowledgeCaptureAndDiscovery/OBA_sparql/",
                                   keep_tmp=tmp_folder)
            except process_repository.InsufficientTokenPermissions:
                raise unittest.SkipTest("Insufficient token permissions. Run `somef configure` (without -a) to set a token with proper scopes.")
            
            assert os.path.isfile(tmp_folder+"/KnowledgeCaptureAndDiscovery_OBA_sparql.zip")

    def test_feature_477(self):
        """
        Test designed to assess if readme.rst files are processed properly
        """
        github_data = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories + "mir_eval", github_data,
                                                                   constants.RepositoryType.LOCAL)
        assert len(text) > 0

    def test_feature_477_2(self):
        """
        Test designed to assess if readme.txt files are processed properly
        """
        github_data = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories + "resolver_deco", github_data,
                                                                   constants.RepositoryType.LOCAL)
        assert len(text) > 0

    def test_feature_466(self):
        """
        Test designed to assess if a readme with non utf-8 encoding can be processed successfully
        """
        github_data = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories + "corpuser", github_data,
                                                                   constants.RepositoryType.LOCAL)
        assert len(text) > 0

    def test_issue_526(self):
        """
        Test designed to see if the files under 'test' repos are ignored. This is a flag.
        """
        github_data = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories + "Widoco", github_data,
                                                                   constants.RepositoryType.LOCAL)
        # after solving issue refernce_publication it must be 3 citation. 1 should the preferred one from the cff file,
        assert len(github_data.results[constants.CAT_CITATION]) == 3

    def test_issue_530(self):
        """
        Test designed to see if repositories with two licenses or citation files get only the outer license or cff.
        This test also applies for COC and contributing guidelines
        """
        github_data = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories + "Widoco", github_data,
                                                                   constants.RepositoryType.LOCAL)
        licenses = github_data.results[constants.CAT_LICENSE]
        citation = github_data.results[constants.CAT_CITATION]
    
        # there are two licenses because the codemeta parser obtains one
        # after extracting the license from citation.cff now we should have 3
        assert len(licenses) == 3 and "LICENSE" or "codemeta" in licenses[0]["source"] and \
            len(citation) == 1 and "example_onto" not in citation[0]["source"]

    def test_issue_611(self):
        """
        Test designed to see if the ontologies in this repo are detected
        """
        github_data = Result()
        text, github_data = process_files.process_repository_files(test_data_repositories + "termlex-main", github_data,
                                                                   constants.RepositoryType.LOCAL)
        assert len(github_data.results[constants.CAT_ONTOLOGIES]) >= 1

    def test_issue_894(self):
        """
        Test that the 'lib' folder is ignored for local repositories. Any author from lib/authors.txt shoulb be found.
        """

        metadata = Result() 
    
        repo_path = test_data_repositories + "somef_repo" 

        readme_text, full_metadata = process_files.process_repository_files( repo_path, metadata, constants.RepositoryType.LOCAL, ignore_test_folder=True, reconcile_authors=False) 
        
        authors = full_metadata.results.get(constants.CAT_AUTHORS, [])

        for entry in authors: 
            source = entry.get("source", "").lower() 
            assert "lib/" not in source, f"Author extracted from ignored folder: {source}" 
            assert "authors.txt" not in source, f"'authors.txt' inside lib/ was incorrectly processed"


    @unittest.skipIf(os.getenv("CI") == "true", "Skipped in CI because it is already verified locally")
    def test_issue_909(self):
        """
        Checks whether a repository with an ambiguous GitHub ref (HTTP 300) works fine.
        The test ensures Somef can handle the repo and produces a JSON output.
        """

        try:
            somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url="https://github.com/Balaje/iceFem",
                            local_repo=None,
                            doc_src=None,
                            in_file=None,
                            output=test_data_path + "test-909.json",
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out= None,
                            pretty=True,
                            missing=False,
                            readme_only=False)
        except process_repository.InsufficientTokenPermissions:
            raise unittest.SkipTest("Insufficient token permissions. Run `somef configure` (without -a) to set a token with proper scopes.")
        
        with open(test_data_path + "test-909.json", "r") as text_file: 
            json_content = json.load(text_file)

        assert json_content is not None
        assert os.path.exists(test_data_path + "test-909.json")

        os.remove(test_data_path + "test-909.json")

    # These tests can only run against the real GitHub API because it requires the ability to verify 
    # that SOMEF downloads the branch or tag requested by the user.
    @unittest.skipIf(os.getenv("CI") == "true", "Skipped in CI because it is already verified locally")
    def test_issue_905_branch(self):
        """
        Checks whether what SOMEF correctly downloads and analyzes a non-default branch
        when the user specifies --branch.
        """
        
        # pom_xml_parser.processed_pom = False  
        try:
            somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url="https://github.com/dgarijo/Widoco/",
                            local_repo=None,
                            doc_src=None,
                            in_file=None,
                            output=test_data_path + "test_905_branch.json",
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out= None,
                            pretty=True,
                            missing=False,
                            readme_only=False,
                            branch="develop")
        except process_repository.InsufficientTokenPermissions:
            raise unittest.SkipTest("Insufficient token permissions. Run `somef configure` (without -a) to set a token with proper scopes.")
        
        with open(test_data_path + "test_905_branch.json", "r") as text_file: 
            json_content = json.load(text_file)

        assert json_content is not None
        assert os.path.exists(test_data_path + "test_905_branch.json")

        code_repository = json_content.get(constants.CAT_CODE_REPOSITORY, [])
        sources = code_repository[0].get("source", [])
        assert any("Widoco/develop" in source for source in sources), "The downloaded branch does not match the requested one."

        os.remove(test_data_path + "test_905_branch.json")


    @unittest.skipIf(os.getenv("CI") == "true", "Skipped in CI because it is already verified locally")
    def test_issue_905_tag(self):
        """
        Checks whether what SOMEF correctly downloads and analyzes a non-default tag
        when the user specifies --tag.
        """
        # pom_xml_parser.processed_pom = False    

        try:
            somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url="https://github.com/dgarijo/Widoco/",
                            local_repo=None,
                            doc_src=None,
                            in_file=None,
                            output=test_data_path + "test_905_tag.json",
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out= None,
                            pretty=True,
                            missing=False,
                            readme_only=False,
                            tag='v1.4.25')
        except process_repository.InsufficientTokenPermissions:
                raise unittest.SkipTest("Insufficient token permissions. Run `somef configure` (without -a) to set a token with proper scopes.")

        with open(test_data_path + "test_905_tag.json", "r") as text_file: 
            json_content = json.load(text_file)

        assert json_content is not None
        assert os.path.exists(test_data_path + "test_905_tag.json")

        version = json_content.get(constants.CAT_VERSION, [])
        source = version[0].get("source", "")
        assert "Widoco/v1.4.25" in source, f"The downloaded tag does not match the requested one. Source: {source}"

        os.remove(test_data_path + "test_905_tag.json") 

    @unittest.skipIf(os.getenv("CI") == "true", "Skipped in CI because it is already verified locally")
    def test_issue_905_commit(self):
        commit_sha = "f567b46b593123e22db5880b4f7fd97c9fe9c94b"

        try:
            somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url="https://github.com/dgarijo/Widoco/",
                            local_repo=None,
                            doc_src=None,
                            in_file=None,
                            output=test_data_path + "test_905_commit.json",
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False,
                            commit=commit_sha)
        except process_repository.InsufficientTokenPermissions:
            raise unittest.SkipTest("Insufficient token permissions. Run `somef configure` (without -a) to set a token with proper scopes.")

        with open(test_data_path + "test_905_commit.json", "r") as text_file:
            json_content = json.load(text_file)

        assert json_content is not None
        assert os.path.exists(test_data_path + "test_905_commit.json")

        date_created = json_content.get(constants.CAT_DATE_CREATED, [])
        assert len(date_created) > 0, "Expected commit date metadata to be present"

        os.remove(test_data_path + "test_905_commit.json")


    @unittest.skipIf(os.getenv("CI") == "true", "Skipped in CI because it is already verified locally")
    def test_codeberg_commit(self):
        commit_sha = "fee07385f8135599c1261b78784b2d99e5157648"

        somef_cli.run_cli(threshold=0.8,
                        ignore_classifiers=False,
                        repo_url="https://codeberg.org/Codeberg/pages-server",
                        local_repo=None,
                        doc_src=None,
                        in_file=None,
                        output=test_data_path + "test_codeberg_commit.json",
                        graph_out=None,
                        graph_format="turtle",
                        codemeta_out=None,
                        pretty=True,
                        missing=False,
                        readme_only=False,
                        commit=commit_sha)

        with open(test_data_path + "test_codeberg_commit.json", "r") as text_file:
            json_content = json.load(text_file)

        assert json_content is not None
        assert os.path.exists(test_data_path + "test_codeberg_commit.json")

        date_created = json_content.get(constants.CAT_DATE_CREATED, [])
        assert len(date_created) > 0, "Expected commit date metadata to be present"

        code_repository = json_content.get(constants.CAT_CODE_REPOSITORY, [])
        commit_in_repo = any(
            entry.get("result", {}).get(constants.PROP_COMMIT) == commit_sha
            for entry in code_repository
        )
        assert commit_in_repo, f"Expected commit SHA {commit_sha} to appear in code_repository"

        os.remove(test_data_path + "test_codeberg_commit.json")


    @unittest.skipIf(os.getenv("CI") == "true", "Skipped in CI because it is already verified locally")
    def test_bitbucket_commit(self):
        commit_sha = "353e5bac96c39931311a63a11e0e7caf11d61e09"

        somef_cli.run_cli(threshold=0.8,
                        ignore_classifiers=False,
                        repo_url="https://bitbucket.org/bitbucketpipelines/pipelines-guide-python",
                        local_repo=None,
                        doc_src=None,
                        in_file=None,
                        output=test_data_path + "test_bitbucket_commit.json",
                        graph_out=None,
                        graph_format="turtle",
                        codemeta_out=None,
                        pretty=True,
                        missing=False,
                        readme_only=False,
                        commit=commit_sha)

        with open(test_data_path + "test_bitbucket_commit.json", "r") as text_file:
            json_content = json.load(text_file)

        assert json_content is not None
        assert os.path.exists(test_data_path + "test_bitbucket_commit.json")

        date_created = json_content.get(constants.CAT_DATE_CREATED, [])
        assert len(date_created) > 0, "Expected commit date metadata to be present"

        code_repository = json_content.get(constants.CAT_CODE_REPOSITORY, [])
        commit_in_repo = any(
            entry.get("result", {}).get(constants.PROP_COMMIT) == commit_sha
            for entry in code_repository
        )
        assert commit_in_repo, f"Expected commit SHA {commit_sha} to appear in code_repository"

        os.remove(test_data_path + "test_bitbucket_commit.json")

def _make_mock_response(status_code, content=b""):
    """Helper: create a minimal mock requests.Response."""
    resp = MagicMock()
    resp.status_code = status_code
    resp.content = content
    if isinstance(content, bytes):
        try:
            resp.text = content.decode("utf-8")
        except UnicodeDecodeError:
            resp.text = None  # e.g. binary zip content, not meant to be read as .text
    else:
        resp.text = content
    resp.headers = {}
    return resp


def _make_zip_bytes(inner_dir="owner_repo"):
    """Helper: build a minimal valid zip archive containing one file."""
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        zf.writestr(f"{inner_dir}/README.md", "# Test")
    return buf.getvalue()

class TestIssue909ArchiveFallback(unittest.TestCase):
    """
    Tests for download_github_files HTTP-300 fallback chain (issue #909).

    GitHub returns HTTP 300 (Multiple Choices) when the short-form archive URL
    /archive/{ref}.zip is ambiguous — i.e. a branch and a tag share the same
    name.  The fix adds a cascade of unambiguous fallback URLs so SOMEF can
    still download the archive instead of crashing.
    """

    @patch("somef.process_repository.rate_limit_get")
    def test_http_300_falls_back_to_refs_heads(self, mock_rlg):
        """
        HTTP 300 on the short-form URL must trigger the refs/heads/ fallback.
        Scenario: balaje/icefem whose default branch 'v2.0' is also a tag name.
        """
        zip_bytes = _make_zip_bytes("balaje_icefem")
        mock_rlg.side_effect = [
            (_make_mock_response(300), ""),                  # /archive/v2.0.zip       → 300
            (_make_mock_response(200, zip_bytes), ""),       # refs/heads/v2.0.zip     → 200
        ]
        with tempfile.TemporaryDirectory() as tmp:
            result = process_repository.download_github_files(tmp, "balaje", "icefem", "v2.0", None, None)

        self.assertIsNotNone(result, "Should succeed via refs/heads/ fallback")
        urls_tried = [c[0][0] for c in mock_rlg.call_args_list]
        self.assertIn("archive/v2.0.zip", urls_tried[0])
        self.assertIn("refs/heads/v2.0.zip", urls_tried[1])

    @patch("somef.process_repository.rate_limit_get")
    def test_http_300_falls_back_to_refs_tags(self, mock_rlg):
        """
        When refs/heads/ also fails, refs/tags/ must be tried next.
        """
        zip_bytes = _make_zip_bytes("owner_repo")
        mock_rlg.side_effect = [
            (_make_mock_response(300), ""),                  # short form        → 300
            (_make_mock_response(404), ""),                  # refs/heads/       → 404
            (_make_mock_response(200, zip_bytes), ""),       # refs/tags/        → 200
        ]
        with tempfile.TemporaryDirectory() as tmp:
            result = process_repository.download_github_files(tmp, "owner", "repo", "v1.0", None, None)

        self.assertIsNotNone(result, "Should succeed via refs/tags/ fallback")
        urls_tried = [c[0][0] for c in mock_rlg.call_args_list]
        self.assertIn("refs/tags/v1.0.zip", urls_tried[2])

    @patch("somef.process_repository.rate_limit_get")
    def test_http_404_falls_back_to_main(self, mock_rlg):
        """
        HTTP 404 on all ref-specific URLs must reach the legacy main.zip fallback.
        """
        zip_bytes = _make_zip_bytes("owner_repo")
        mock_rlg.side_effect = [
            (_make_mock_response(404), ""),  # short form
            (_make_mock_response(404), ""),  # refs/heads/
            (_make_mock_response(404), ""),  # refs/tags/
            (_make_mock_response(200, zip_bytes), ""),  # main.zip → 200
        ]
        with tempfile.TemporaryDirectory() as tmp:
            result = process_repository.download_github_files(tmp, "owner", "repo", "oldmaster", None, None)

        self.assertIsNotNone(result, "Should succeed via main.zip fallback")
        urls_tried = [c[0][0] for c in mock_rlg.call_args_list]
        self.assertIn("archive/main.zip", urls_tried[-1])

    @patch("somef.process_repository.rate_limit_get")
    def test_all_fallbacks_fail_returns_none_not_exit(self, mock_rlg):
        """
        When all four candidate URLs fail, download_github_files must return None
        instead of calling sys.exit() (which would crash the whole process).
        """
        mock_rlg.return_value = (_make_mock_response(404), "")
        with tempfile.TemporaryDirectory() as tmp:
            result = process_repository.download_github_files(tmp, "owner", "repo", "branch", None, None)

        self.assertIsNone(result)
        # All four candidates should have been attempted
        self.assertEqual(mock_rlg.call_count, 4)

    @patch("somef.process_repository.rate_limit_get")
    def test_size_limit_stops_loop_immediately(self, mock_rlg):
        """
        When rate_limit_get returns None (size limit exceeded), the fallback loop
        must stop immediately — there is no point retrying other URLs for the same
        oversized archive.
        """
        mock_rlg.return_value = (None, None)
        with tempfile.TemporaryDirectory() as tmp:
            result = process_repository.download_github_files(tmp, "owner", "repo", "main", None, None)

        self.assertIsNone(result)
        self.assertEqual(mock_rlg.call_count, 1, "Should stop after first None response")




class TestRateLimitGetHeadRequest(unittest.TestCase):
    """
    Tests for the socket-leak fix in rate_limit_get (issue #909 follow-up).

    The previous implementation used requests.get(..., stream=True) to inspect
    the Content-Length header before downloading.  A streaming GET opens a full
    TCP connection whose socket is never released if the stream body is never
    read and the response is never closed.  The fix uses requests.head() instead,
    which retrieves headers only and whose connection is explicitly closed.
    """

    @patch("somef.process_repository.requests.get")
    @patch("somef.process_repository.requests.head")
    def test_head_used_instead_of_streaming_get(self, mock_head, mock_get):
        """rate_limit_get must call requests.head() (not streaming GET) for size check."""
        head_resp = MagicMock()
        head_resp.headers = {"Content-Length": "1024"}
        head_resp.close = MagicMock()
        mock_head.return_value = head_resp

        get_resp = MagicMock()
        get_resp.status_code = 200
        get_resp.headers = {}
        # Simulate a small non-streaming response
        get_resp.iter_content = MagicMock(return_value=iter([b"data"]))
        mock_get.return_value = get_resp

        process_repository.rate_limit_get(
            "https://github.com/owner/repo/archive/main.zip"
        )

        mock_head.assert_called_once()
        head_resp.close.assert_called_once()

    @patch("somef.process_repository.requests.get")
    @patch("somef.process_repository.requests.head")
    @patch("somef.process_repository.configuration.get_configuration_file")
    def test_head_response_closed_on_size_exceeded(self, mock_config, mock_head, mock_get):
        """
        The HEAD response must be closed even when the size check triggers an
        early return — otherwise the connection stays open in the pool indefinitely.
        """
        mock_config.return_value = {constants.CONF_DOWNLOAD_LIMIT_MB: constants.SIZE_DOWNLOAD_LIMIT_MB}
        oversized = (constants.SIZE_DOWNLOAD_LIMIT_MB + 1) * 1024 * 1024
        head_resp = MagicMock()
        head_resp.headers = {"Content-Length": str(oversized)}
        head_resp.close = MagicMock()
        mock_head.return_value = head_resp

        result, _ = process_repository.rate_limit_get(
            "https://github.com/owner/repo/archive/main.zip"
        )

        self.assertIsNone(result)
        head_resp.close.assert_called_once()
        mock_get.assert_not_called()  # full GET should never be issued


    @patch("somef.process_repository.requests.get")
    @patch("somef.process_repository.requests.head")
    @patch("somef.process_repository.configuration.get_configuration_file")
    def test_rate_limit_get_reads_limit_from_config(self, mock_config, mock_head, mock_get):
        """When size_limit_mb=None, rate_limit_get must read from config file."""
        mock_config.return_value = {"download_limit_mb": 500}
        head_resp = MagicMock()
        head_resp.headers = {"Content-Length": str(300 * 1024 * 1024)}  # 300 MB
        head_resp.close = MagicMock()
        mock_head.return_value = head_resp

        result, _ = process_repository.rate_limit_get(
            "https://github.com/owner/repo/archive/main.zip"
        )

        # 300 MB > 200 should warning but we have set 500 
        mock_get.assert_called_once() 


    @patch("somef.configuration.json.dump")
    @patch("somef.configuration.Path")
    @patch("somef.configuration.os.makedirs")
    @patch("nltk.download")
    def test_configure_saves_download_limit(self, mock_nltk, mock_makedirs, mock_path_cls, mock_json_dump):
        """
        Verifies that configure(download_limit_mb=X) persists the value to the configuration file.
        Mocks json.dump at the configuration module level and checks that the written JSON
        contains {"download_limit_mb": 500}.
        """
        configuration.configure(download_limit_mb=500)
        args, _ = mock_json_dump.call_args
        assert args[0]["download_limit_mb"] == 500


    @patch("somef.configuration.json.load", return_value={"download_limit_mb": 500})
    @patch("somef.configuration.Path")
    def test_get_configuration_file_returns_download_limit(self, mock_path_cls, mock_json_load):
        """
        Verifies that get_configuration_file() reads the download_limit_mb key from the config file.
        Mocks Path and json.load to return a config with download_limit_mb=500,
        and asserts the returned dict contains that value.
        """
        instance = mock_path_cls.return_value
        instance.expanduser.return_value = instance
        instance.exists.return_value = True
        
        config = configuration.get_configuration_file()
        assert config["download_limit_mb"] == 500


    @patch("somef.process_repository.download_github_files")
    def test_download_repository_files_propagates_limit(self, mock_dl):
        """
        Verifies that download_limit is propagated from download_repository_files
        to download_github_files. Mocks download_github_files, calls
        download_repository_files with download_limit=500, and asserts that
        download_github_files receives 500 as its last argument.
        """
        with tempfile.TemporaryDirectory() as tmp:
            process_repository.download_repository_files(
                "owner", "repo", "main", constants.RepositoryType.GITHUB,
                tmp, None, None, 500
            )
        mock_dl.assert_called_once_with(tmp, "owner", "repo", "main", None, 500)


class TestFetchCommitMetadata(unittest.TestCase):

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_fetch_commit_metadata_adds_author(self, mock_rlg, mock_resolve):
        mock_resolve.side_effect = lambda m, *a, **kw: m
        mock_resp = _make_mock_response(200)
        mock_resp.json = MagicMock(return_value={
            "sha": "abc123def456",
            "commit": {
                "author": {
                    "name": "Test User",
                    "email": "test@example.com",
                    "date": "2024-01-15T10:30:00Z"
                }
            },
            "author": {"login": "testuser"},
            "html_url": "https://github.com/testowner/testrepo/commit/abc123def456"
        })
        mock_rlg.return_value = (mock_resp, "2024-01-15")

        repo_metadata = Result()
        headers = {"Authorization": "token test"}
        result = process_repository.fetch_commit_metadata(
            repo_metadata, constants.RepositoryType.GITHUB, "abc123def456", headers,
            repo_api_base_url="https://api.github.com/repos/testowner/testrepo"
        )

        authors = result.results.get(constants.CAT_AUTHORS, [])
        self.assertGreater(len(authors), 0, "Commit author should be present")
        self.assertEqual(authors[0]["result"]["value"], "testuser")

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_fetch_commit_metadata_adds_date(self, mock_rlg, mock_resolve):
        mock_resolve.side_effect = lambda m, *a, **kw: m
        mock_resp = _make_mock_response(200)
        mock_resp.json = MagicMock(return_value={
            "sha": "abc123def456",
            "commit": {
                "author": {
                    "name": "Test User",
                    "email": "test@example.com",
                    "date": "2024-01-15T10:30:00Z"
                }
            },
            "html_url": "https://github.com/testowner/testrepo/commit/abc123def456"
        })
        mock_rlg.return_value = (mock_resp, "2024-01-15")

        repo_metadata = Result()
        headers = {}
        result = process_repository.fetch_commit_metadata(
            repo_metadata, constants.RepositoryType.GITHUB, "abc123def456", headers,
            repo_api_base_url="https://api.github.com/repos/testowner/testrepo"
        )

        dates = result.results.get(constants.CAT_DATE_CREATED, [])
        self.assertGreater(len(dates), 0, "Commit date should be present")
        self.assertEqual(dates[0]["result"]["value"], "2024-01-15T10:30:00Z")

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_fetch_commit_metadata_handles_missing_commit(self, mock_rlg, mock_resolve):
        mock_resolve.side_effect = lambda m, *a, **kw: m
        mock_resp = _make_mock_response(404)
        mock_rlg.return_value = (mock_resp, "")

        repo_metadata = Result()
        result = process_repository.fetch_commit_metadata(
            repo_metadata, constants.RepositoryType.GITHUB, "nonexistent_sha", {},
            repo_api_base_url="https://api.github.com/repos/testowner/testrepo"
        )
        self.assertEqual(len(result.results), 1)

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_fetch_commit_metadata_handles_none_response(self, mock_rlg, mock_resolve):
        mock_resolve.side_effect = lambda m, *a, **kw: m
        mock_rlg.return_value = (None, None)

        repo_metadata = Result()
        result = process_repository.fetch_commit_metadata(
            repo_metadata, constants.RepositoryType.GITHUB, "abc123", {},
            repo_api_base_url="https://api.github.com/repos/testowner/testrepo"
        )
        self.assertEqual(len(result.results), 1)

class TestResolveReleaseCommits(unittest.TestCase):
    """
    Tests for the resolve_release_commits function that resolves each release's
    tag to a commit SHA using the GitHub /tags endpoint.
    """

    @patch("somef.process_repository.get_all_paginated_results")
    def test_resolve_release_commits_adds_sha(self, mock_get_tags):
        """
        When a release tag matches a tag from the /tags endpoint, the commit SHA
        should be written into the release result dict.
        """
        mock_get_tags.return_value = [
            {"name": "v1.0.0", "commit": {"sha": "aaa111", "url": ""}},
            {"name": "v2.0.0", "commit": {"sha": "bbb222", "url": ""}},
        ]

        repo_metadata = Result()
        release_1 = {
            constants.PROP_RESULT: {
                constants.PROP_TYPE: constants.RELEASE,
                constants.PROP_VALUE: "https://github.com/owner/repo/releases/tag/v1.0.0",
                constants.PROP_TAG: "v1.0.0",
            },
            constants.PROP_CONFIDENCE: 1,
            constants.PROP_TECHNIQUE: constants.TECHNIQUE_GITHUB_API,
        }
        release_2 = {
            constants.PROP_RESULT: {
                constants.PROP_TYPE: constants.RELEASE,
                constants.PROP_VALUE: "https://github.com/owner/repo/releases/tag/v2.0.0",
                constants.PROP_TAG: "v2.0.0",
            },
            constants.PROP_CONFIDENCE: 1,
            constants.PROP_TECHNIQUE: constants.TECHNIQUE_GITHUB_API,
        }
        repo_metadata.results[constants.CAT_RELEASES] = [release_1, release_2]

        result = process_repository.resolve_release_commits(
            repo_metadata,
            constants.RepositoryType.GITHUB,
            {},
            repo_api_base_url="https://api.github.com/repos/owner/repo"
        )

        releases = result.results[constants.CAT_RELEASES]
        self.assertEqual(releases[0][constants.PROP_RESULT].get(constants.PROP_COMMIT), "aaa111")
        self.assertEqual(releases[1][constants.PROP_RESULT].get(constants.PROP_COMMIT), "bbb222")

    @patch("somef.process_repository.get_all_paginated_results")
    def test_resolve_release_commits_skips_unmatched_tag(self, mock_get_tags):
        """
        Releases whose tag is not present in the /tags response should not get
        a commit SHA.
        """
        mock_get_tags.return_value = [
            {"name": "v1.0.0", "commit": {"sha": "aaa111", "url": ""}},
        ]

        repo_metadata = Result()
        release = {
            constants.PROP_RESULT: {
                constants.PROP_TYPE: constants.RELEASE,
                constants.PROP_VALUE: "https://github.com/owner/repo/releases/tags/unknown",
                constants.PROP_TAG: "unknown",
            },
            constants.PROP_CONFIDENCE: 1,
            constants.PROP_TECHNIQUE: constants.TECHNIQUE_GITHUB_API,
        }
        repo_metadata.results[constants.CAT_RELEASES] = [release]

        result = process_repository.resolve_release_commits(
            repo_metadata,
            constants.RepositoryType.GITHUB,
            {},
            repo_api_base_url="https://api.github.com/repos/owner/repo"
        )

        resolved = result.results[constants.CAT_RELEASES][0][constants.PROP_RESULT]
        self.assertIsNone(resolved.get(constants.PROP_COMMIT),
                          "An unknown tag should not receive a commit SHA")

    @patch("somef.process_repository.get_all_paginated_results")
    def test_resolve_release_commits_no_tags(self, mock_get_tags):
        """
        When the /tags endpoint returns an empty list, releases should be
        left untouched.
        """
        mock_get_tags.return_value = []

        repo_metadata = Result()
        release = {
            constants.PROP_RESULT: {
                constants.PROP_TYPE: constants.RELEASE,
                constants.PROP_VALUE: "https://github.com/owner/repo/releases/tag/v1.0.0",
                constants.PROP_TAG: "v1.0.0",
            },
            constants.PROP_CONFIDENCE: 1,
            constants.PROP_TECHNIQUE: constants.TECHNIQUE_GITHUB_API,
        }
        repo_metadata.results[constants.CAT_RELEASES] = [release]

        result = process_repository.resolve_release_commits(
            repo_metadata,
            constants.RepositoryType.GITHUB,
            {},
            repo_api_base_url="https://api.github.com/repos/owner/repo"
        )

        resolved = result.results[constants.CAT_RELEASES][0][constants.PROP_RESULT]
        self.assertIsNone(resolved.get(constants.PROP_COMMIT))

    @patch("somef.process_repository.get_all_paginated_results")
    def test_resolve_release_commits_no_releases(self, mock_get_tags):
        """
        When there are no releases in the metadata, resolve_release_commits
        should not crash and should not query the /tags endpoint.
        """
        mock_get_tags.return_value = [
            {"name": "v1.0.0", "commit": {"sha": "aaa111", "url": ""}},
        ]

        repo_metadata = Result()
        result = process_repository.resolve_release_commits(
            repo_metadata,
            constants.RepositoryType.GITHUB,
            {},
            repo_api_base_url="https://api.github.com/repos/owner/repo"
        )

        self.assertEqual(len(result.results), 1)


class TestFetchCommitMetadataGitLab(unittest.TestCase):
    """
    Tests for fetch_commit_metadata with GitLab API response format.
    GitLab returns flat fields (author_name, authored_date, web_url) instead of
    nested objects like GitHub.
    """

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_gitlab_fetch_commit_metadata_adds_author(self, mock_rlg, mock_resolve):
        """GitLab commit author should be read from author_name."""
        mock_resolve.side_effect = lambda m, *a, **kw: m
        mock_resp = _make_mock_response(200)
        mock_resp.json = MagicMock(return_value={
            "id": "abc123def456",
            "author_name": "GitLab User",
            "authored_date": "2024-01-15T10:30:00.000Z",
            "committed_date": "2024-01-15T10:35:00.000Z",
            "web_url": "https://gitlab.com/testowner/testrepo/-/commit/abc123def456"
        })
        mock_rlg.return_value = (mock_resp, "2024-01-15")

        repo_metadata = Result()
        headers = {}
        result = process_repository.fetch_commit_metadata(
            repo_metadata,
            constants.RepositoryType.GITLAB,
            "abc123def456",
            headers,
            project_api_url="https://gitlab.com/api/v4/projects/123"
        )

        authors = result.results.get(constants.CAT_AUTHORS, [])
        self.assertGreater(len(authors), 0, "GitLab commit author should be present")
        author_value = authors[0]["result"]["value"]
        self.assertEqual(author_value, "GitLab User")

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_gitlab_fetch_commit_metadata_adds_date(self, mock_rlg, mock_resolve):
        """GitLab commit date should prefer authored_date."""
        mock_resolve.side_effect = lambda m, *a, **kw: m
        mock_resp = _make_mock_response(200)
        mock_resp.json = MagicMock(return_value={
            "id": "abc123def456",
            "author_name": "GitLab User",
            "authored_date": "2024-01-15T10:30:00.000Z",
            "web_url": "https://gitlab.com/testowner/testrepo/-/commit/abc123def456"
        })
        mock_rlg.return_value = (mock_resp, "2024-01-15")

        repo_metadata = Result()
        headers = {}
        result = process_repository.fetch_commit_metadata(
            repo_metadata,
            constants.RepositoryType.GITLAB,
            "abc123def456",
            headers,
            project_api_url="https://gitlab.com/api/v4/projects/123"
        )

        dates = result.results.get(constants.CAT_DATE_CREATED, [])
        self.assertGreater(len(dates), 0, "GitLab commit date should be present")
        date_value = dates[0]["result"]["value"]
        self.assertEqual(date_value, "2024-01-15T10:30:00.000Z")

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_gitlab_fetch_commit_metadata_adds_url(self, mock_rlg, mock_resolve):
        """GitLab commit URL should be read from web_url."""
        mock_resolve.side_effect = lambda m, *a, **kw: m
        mock_resp = _make_mock_response(200)
        mock_resp.json = MagicMock(return_value={
            "id": "abc123def456",
            "author_name": "GitLab User",
            "authored_date": "2024-01-15T10:30:00.000Z",
            "web_url": "https://gitlab.com/testowner/testrepo/-/commit/abc123def456"
        })
        mock_rlg.return_value = (mock_resp, "2024-01-15")

        repo_metadata = Result()
        headers = {}
        result = process_repository.fetch_commit_metadata(
            repo_metadata,
            constants.RepositoryType.GITLAB,
            "abc123def456",
            headers,
            project_api_url="https://gitlab.com/api/v4/projects/123"
        )

        urls = result.results.get(constants.CAT_CODE_REPOSITORY, [])
        self.assertGreater(len(urls), 0, "GitLab commit URL should be present")
        url_value = urls[0]["result"]["value"]
        self.assertEqual(url_value, "https://gitlab.com/testowner/testrepo/-/commit/abc123def456")

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_gitlab_fetch_commit_metadata_handles_404(self, mock_rlg, mock_resolve):
        """GitLab 404 should not crash."""
        mock_resolve.side_effect = lambda m, *a, **kw: m
        mock_resp = _make_mock_response(404)
        mock_rlg.return_value = (mock_resp, "")

        repo_metadata = Result()
        headers = {}
        result = process_repository.fetch_commit_metadata(
            repo_metadata,
            constants.RepositoryType.GITLAB,
            "nonexistent",
            headers,
            project_api_url="https://gitlab.com/api/v4/projects/123"
        )

        self.assertEqual(len(result.results), 1)

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_gitlab_fetch_commit_metadata_no_project_api_url(self, mock_rlg, mock_resolve):
        """When project_api_url is missing for GitLab, return early."""
        mock_resolve.side_effect = lambda m, *a, **kw: m

        repo_metadata = Result()
        result = process_repository.fetch_commit_metadata(
            repo_metadata,
            constants.RepositoryType.GITLAB,
            "abc123",
            {}
        )

        self.assertEqual(len(result.results), 1)

class TestFetchCommitMetadataCodeberg(unittest.TestCase):
    """
    Tests for fetch_commit_metadata with Codeberg (Gitea/Forgejo) API.
    Codeberg uses a GitHub-compatible format for commit responses.
    """

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_codeberg_fetch_commit_metadata_adds_author(self, mock_rlg, mock_resolve):
        """Codeberg commit author should be read from author.login."""
        mock_resolve.side_effect = lambda m, *a, **kw: m
        mock_resp = _make_mock_response(200)
        mock_resp.json = MagicMock(return_value={
            "sha": "abc123def456",
            "commit": {
                "author": {
                    "name": "Codeberg User",
                    "date": "2024-01-15T10:30:00Z"
                }
            },
            "author": {"login": "codeberguser"},
            "html_url": "https://codeberg.org/owner/repo/commit/abc123def456"
        })
        mock_rlg.return_value = (mock_resp, "2024-01-15")

        repo_metadata = Result()
        headers = {}
        result = process_repository.fetch_commit_metadata(
            repo_metadata, constants.RepositoryType.CODEBERG, "abc123def456", headers,
            repo_api_base_url="https://codeberg.org/api/v1/repos/owner/repo"
        )

        authors = result.results.get(constants.CAT_AUTHORS, [])
        self.assertGreater(len(authors), 0, "Codeberg commit author should be present")
        self.assertEqual(authors[0]["result"]["value"], "codeberguser")

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_codeberg_fetch_commit_metadata_handles_404(self, mock_rlg, mock_resolve):
        """Codeberg 404 should not crash."""
        mock_resolve.side_effect = lambda m, *a, **kw: m
        mock_resp = _make_mock_response(404)
        mock_rlg.return_value = (mock_resp, "")

        repo_metadata = Result()
        result = process_repository.fetch_commit_metadata(
            repo_metadata, constants.RepositoryType.CODEBERG, "nonexistent", {},
            repo_api_base_url="https://codeberg.org/api/v1/repos/owner/repo"
        )
        self.assertEqual(len(result.results), 1)


class TestFetchCommitMetadataBitbucket(unittest.TestCase):
    """
    Tests for fetch_commit_metadata with Bitbucket API.
    Bitbucket returns flat fields (author.nickname, date, links.html.href).
    """

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_bitbucket_fetch_commit_metadata_adds_author(self, mock_rlg, mock_resolve):
        """Bitbucket commit author should be read from author.nickname."""
        mock_resolve.side_effect = lambda m, *a, **kw: m
        mock_resp = _make_mock_response(200)
        mock_resp.json = MagicMock(return_value={
            "hash": "abc123def456",
            "author": {
                "nickname": "bitbucketuser",
                "user": {"nickname": "bitbucketuser"}
            },
            "date": "2024-01-15T10:30:00Z",
            "links": {
                "html": {"href": "https://bitbucket.org/owner/repo/commit/abc123def456"}
            }
        })
        mock_rlg.return_value = (mock_resp, "2024-01-15")

        repo_metadata = Result()
        headers = {}
        result = process_repository.fetch_commit_metadata(
            repo_metadata, constants.RepositoryType.BITBUCKET, "abc123def456", headers,
            repo_api_base_url="https://api.bitbucket.org/2.0/repositories/owner/repo"
        )

        authors = result.results.get(constants.CAT_AUTHORS, [])
        self.assertGreater(len(authors), 0, "Bitbucket commit author should be present")
        self.assertEqual(authors[0]["result"]["value"], "bitbucketuser")

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_bitbucket_fetch_commit_metadata_adds_date(self, mock_rlg, mock_resolve):
        """Bitbucket commit date should be read from date field."""
        mock_resolve.side_effect = lambda m, *a, **kw: m
        mock_resp = _make_mock_response(200)
        mock_resp.json = MagicMock(return_value={
            "hash": "abc123def456",
            "author": {"nickname": "user"},
            "date": "2024-01-15T10:30:00Z",
            "links": {
                "html": {"href": "https://bitbucket.org/owner/repo/commit/abc123def456"}
            }
        })
        mock_rlg.return_value = (mock_resp, "2024-01-15")

        repo_metadata = Result()
        headers = {}
        result = process_repository.fetch_commit_metadata(
            repo_metadata, constants.RepositoryType.BITBUCKET, "abc123def456", headers,
            repo_api_base_url="https://api.bitbucket.org/2.0/repositories/owner/repo"
        )

        dates = result.results.get(constants.CAT_DATE_CREATED, [])
        self.assertGreater(len(dates), 0, "Bitbucket commit date should be present")
        self.assertEqual(dates[0]["result"]["value"], "2024-01-15T10:30:00Z")

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_bitbucket_fetch_commit_metadata_adds_url(self, mock_rlg, mock_resolve):
        """Bitbucket commit URL should be read from links.html.href."""
        mock_resolve.side_effect = lambda m, *a, **kw: m
        mock_resp = _make_mock_response(200)
        mock_resp.json = MagicMock(return_value={
            "hash": "abc123def456",
            "author": {"nickname": "user"},
            "date": "2024-01-15T10:30:00Z",
            "links": {
                "html": {"href": "https://bitbucket.org/owner/repo/commit/abc123def456"}
            }
        })
        mock_rlg.return_value = (mock_resp, "2024-01-15")

        repo_metadata = Result()
        headers = {}
        result = process_repository.fetch_commit_metadata(
            repo_metadata, constants.RepositoryType.BITBUCKET, "abc123def456", headers,
            repo_api_base_url="https://api.bitbucket.org/2.0/repositories/owner/repo"
        )

        urls = result.results.get(constants.CAT_CODE_REPOSITORY, [])
        self.assertGreater(len(urls), 0, "Bitbucket commit URL should be present")
        url_value = urls[0]["result"]["value"]
        self.assertEqual(url_value, "https://bitbucket.org/owner/repo/commit/abc123def456")

    @patch("somef.process_repository.resolve_release_commits")
    @patch("somef.process_repository.rate_limit_get")
    def test_bitbucket_fetch_commit_metadata_handles_404(self, mock_rlg, mock_resolve):
        """Bitbucket 404 should not crash."""
        mock_resolve.side_effect = lambda m, *a, **kw: m
        mock_resp = _make_mock_response(404)
        mock_rlg.return_value = (mock_resp, "")

        repo_metadata = Result()
        result = process_repository.fetch_commit_metadata(
            repo_metadata, constants.RepositoryType.BITBUCKET, "nonexistent", {},
            repo_api_base_url="https://api.bitbucket.org/2.0/repositories/owner/repo"
        )
        self.assertEqual(len(result.results), 1)


class TestResolveReleaseCommitsBitbucket(unittest.TestCase):
    """
    Tests for resolve_release_commits with Bitbucket API.
    Bitbucket tags return target.hash instead of commit.sha.
    """

    @patch("somef.process_repository.get_all_paginated_results")
    def test_bitbucket_resolve_release_commits_adds_sha(self, mock_get_tags):
        """Bitbucket tag SHA should be read from target.hash."""
        mock_get_tags.return_value = [
            {"name": "v1.0.0", "target": {"hash": "aaa111"}},
            {"name": "v2.0.0", "target": {"hash": "bbb222"}},
        ]

        repo_metadata = Result()
        release = {
            constants.PROP_RESULT: {
                constants.PROP_TYPE: constants.RELEASE,
                constants.PROP_VALUE: "https://bitbucket.org/owner/repo/src/v1.0.0",
                constants.PROP_TAG: "v1.0.0",
            },
            constants.PROP_CONFIDENCE: 1,
            constants.PROP_TECHNIQUE: constants.TECHNIQUE_BITBUCKET_API,
        }
        repo_metadata.results[constants.CAT_RELEASES] = [release]

        result = process_repository.resolve_release_commits(
            repo_metadata, constants.RepositoryType.BITBUCKET, {},
            repo_api_base_url="https://api.bitbucket.org/2.0/repositories/owner/repo"
        )

        releases = result.results[constants.CAT_RELEASES]
        self.assertEqual(releases[0][constants.PROP_RESULT].get(constants.PROP_COMMIT), "aaa111")

    @patch("somef.process_repository.get_all_paginated_results")
    def test_bitbucket_resolve_release_commits_skips_unmatched(self, mock_get_tags):
        """Unmatched Bitbucket tag should not get a SHA."""
        mock_get_tags.return_value = [
            {"name": "v1.0.0", "target": {"hash": "aaa111"}},
        ]

        repo_metadata = Result()
        release = {
            constants.PROP_RESULT: {
                constants.PROP_TYPE: constants.RELEASE,
                constants.PROP_VALUE: "https://bitbucket.org/owner/repo/src/unknown",
                constants.PROP_TAG: "unknown",
            },
            constants.PROP_CONFIDENCE: 1,
            constants.PROP_TECHNIQUE: constants.TECHNIQUE_BITBUCKET_API,
        }
        repo_metadata.results[constants.CAT_RELEASES] = [release]

        result = process_repository.resolve_release_commits(
            repo_metadata, constants.RepositoryType.BITBUCKET, {},
            repo_api_base_url="https://api.bitbucket.org/2.0/repositories/owner/repo"
        )

        resolved = result.results[constants.CAT_RELEASES][0][constants.PROP_RESULT]
        self.assertIsNone(resolved.get(constants.PROP_COMMIT))


class TestIssue510LicenseFallback(unittest.TestCase):
    """
    Tests for the license-file fallback in load_gitlab_repository_metadata
    (part of issue #510).

    Previously the fallback license URL was hardcoded to '.../-/raw/master/LICENSE'
    regardless of the repo's real default_branch. Now it must:
      1. try default_branch first
      2. fall back to the "other" common convention (main <-> master) if that fails
    """

    def _mock_project_details_response(self, default_branch="main"):
        resp = MagicMock()
        resp.json.return_value = {
            "defaultBranch": default_branch,
            "topics": None,
            "star_count": 0,
            "forks_count": 0,
        }
        return resp

    @patch("somef.process_repository.requests.get")
    @patch("somef.process_repository.get_all_gitlab_releases")
    @patch("somef.process_repository.get_project_id")
    @patch("somef.process_repository.rate_limit_get")
    def test_license_tries_default_branch_then_falls_back_to_master(
        self, mock_rlg, mock_project_id, mock_releases, mock_requests_get
    ):
        """default_branch='main' -> primary LICENSE at 'main' 404s -> fallback tries 'master'."""
        mock_rlg.return_value = (self._mock_project_details_response("main"), "")
        mock_project_id.return_value = "12345"
        mock_releases.return_value = []
        mock_requests_get.side_effect = [
            _make_mock_response(404),  # .../-/raw/main/LICENSE
            _make_mock_response(200, b"MIT License"),  # .../-/raw/master/LICENSE
        ]

        repo_metadata = Result()
        process_repository.load_gitlab_repository_metadata(
            repo_metadata, "https://gitlab.com/owner/repo"
        )

        urls_tried = [c.args[0] for c in mock_requests_get.call_args_list]
        self.assertIn("/-/raw/main/LICENSE", urls_tried[0])
        self.assertIn("/-/raw/master/LICENSE", urls_tried[1])

    @patch("somef.process_repository.requests.get")
    @patch("somef.process_repository.get_all_gitlab_releases")
    @patch("somef.process_repository.get_project_id")
    @patch("somef.process_repository.rate_limit_get")
    def test_license_default_branch_master_falls_back_to_main(
        self, mock_rlg, mock_project_id, mock_releases, mock_requests_get
    ):
        """default_branch='master' -> primary LICENSE at 'master' 404s -> fallback tries 'main'."""
        mock_rlg.return_value = (self._mock_project_details_response("master"), "")
        mock_project_id.return_value = "12345"
        mock_releases.return_value = []
        mock_requests_get.side_effect = [
            _make_mock_response(404),  # .../-/raw/master/LICENSE
            _make_mock_response(200, b"MIT License"),  # .../-/raw/main/LICENSE
        ]

        repo_metadata = Result()
        process_repository.load_gitlab_repository_metadata(
            repo_metadata, "https://gitlab.com/owner/repo"
        )

        urls_tried = [c.args[0] for c in mock_requests_get.call_args_list]
        self.assertIn("/-/raw/master/LICENSE", urls_tried[0])
        self.assertIn("/-/raw/main/LICENSE", urls_tried[1])

    @patch("somef.process_repository.requests.get")
    @patch("somef.process_repository.get_all_gitlab_releases")
    @patch("somef.process_repository.get_project_id")
    @patch("somef.process_repository.rate_limit_get")
    def test_license_default_branch_hit_skips_fallback(
        self, mock_rlg, mock_project_id, mock_releases, mock_requests_get
    ):
        """If the primary LICENSE request succeeds, the fallback URL must never be requested."""
        mock_rlg.return_value = (self._mock_project_details_response("main"), "")
        mock_project_id.return_value = "12345"
        mock_releases.return_value = []
        mock_requests_get.side_effect = [
            _make_mock_response(200, b"MIT License"),  # .../-/raw/main/LICENSE succeeds
        ]

        repo_metadata = Result()
        process_repository.load_gitlab_repository_metadata(
            repo_metadata, "https://gitlab.com/owner/repo"
        )

        self.assertEqual(mock_requests_get.call_count, 1)


    @patch("somef.process_repository.time.sleep")
    @patch("somef.process_repository.requests.get")
    def test_get_project_id_retries_on_429(self, mock_get, mock_sleep):
        def resp(code):
            r = MagicMock(); r.status_code = code; r.headers = {}
            r.content = b'{"project_id":42,"x":1}'; return r
        mock_get.side_effect = [resp(429), resp(200)]
        with patch("somef.process_repository.gitlab_header_template", return_value={}):
            pid = process_repository.get_project_id("https://gitlab.com/api/v4/projects/a%2Fb", False)
        self.assertEqual(pid, "42")


class TestIssue1176GitlabNullReadme(unittest.TestCase):
    """Regression tests for #1176: GitLab returns readme_url=None when there is no README."""

    def _mock_project_details_response(self, readme_url):
        resp = MagicMock()
        resp.json.return_value = {
            "defaultBranch": "main",
            "topics": None,
            "star_count": 0,
            "forks_count": 0,
            "readme_url": readme_url,
        }
        return resp

    @patch("somef.process_repository.requests.get")
    @patch("somef.process_repository.get_all_gitlab_releases")
    @patch("somef.process_repository.get_project_id")
    @patch("somef.process_repository.rate_limit_get")
    def test_null_readme_url_is_not_added(
        self, mock_rlg, mock_project_id, mock_releases, mock_requests_get
    ):
        mock_rlg.return_value = (self._mock_project_details_response(None), "")
        mock_project_id.return_value = "12345"
        mock_releases.return_value = []
        mock_requests_get.return_value = _make_mock_response(404)

        repo_metadata = Result()
        process_repository.load_gitlab_repository_metadata(
            repo_metadata, "https://gitlab.com/owner/repo"
        )

        self.assertNotIn(constants.CAT_README_URL, repo_metadata.results)

    @patch("somef.process_repository.requests.get")
    @patch("somef.process_repository.get_all_gitlab_releases")
    @patch("somef.process_repository.get_project_id")
    @patch("somef.process_repository.rate_limit_get")
    def test_valid_readme_url_is_added(
        self, mock_rlg, mock_project_id, mock_releases, mock_requests_get
    ):
        readme_url = "https://gitlab.com/owner/repo/-/blob/main/README.md"
        mock_rlg.return_value = (self._mock_project_details_response(readme_url), "")
        mock_project_id.return_value = "12345"
        mock_releases.return_value = []
        mock_requests_get.return_value = _make_mock_response(404)

        repo_metadata = Result()
        process_repository.load_gitlab_repository_metadata(
            repo_metadata, "https://gitlab.com/owner/repo"
        )

        readmes = repo_metadata.results[constants.CAT_README_URL]
        self.assertEqual(
            readmes[0][constants.PROP_RESULT][constants.PROP_VALUE], readme_url
        )
