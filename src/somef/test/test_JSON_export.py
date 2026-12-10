import json
import os
import unittest
import requests
from pathlib import Path
from unittest.mock import patch
from .. import somef_cli
from .. import process_repository
from ..export import json_export
from ..utils import constants

test_data_path = str(Path(__file__).parent / "test_data") + os.path.sep
test_data_repositories = str(Path(__file__).parent / "test_data" / "repositories") + os.path.sep
test_data_api_json = str(Path(__file__).parent / "test_data" / "api_responses") + os.path.sep

class TestJSONExport(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Runs somef_cli once and saves the JSON"""
        # cls.json_file = test_data_path + "test_json_widoco_export.json"
        cls.api_results_file = test_data_api_json + "widoco_api_response.json"
        with open(cls.api_results_file, "r", encoding="utf-8") as f:
            cls.json_content= json.load(f)

        # somef_cli.run_cli(threshold=0.8,
        #                   ignore_classifiers=False,
        #                   repo_url="https://github.com/dgarijo/Widoco",
        #                   local_repo=None,
        #                   doc_src=None,
        #                   in_file=None,
        #                   output=cls.json_file,
        #                   graph_out=None,
        #                   graph_format="turtle",
        #                   codemeta_out=None,
        #                   pretty=True,
        #                   missing=False,
        #                   readme_only=False)

        # with open(cls.json_file, "r") as f:
        #     cls.json_content = json.load(f)

    # def test_issue_417(self):
    #     """Checks whether a repository correctly extracts to Codemeta"""


    #     somef_cli.run_cli(threshold=0.8,
    #                       ignore_classifiers=False,
    #                       repo_url="https://github.com/dgarijo/Widoco",
    #                       local_repo=None,              
    #                       doc_src=None,
    #                       in_file=None,
    #                       output=None,
    #                       graph_out=None,
    #                       graph_format="turtle",
    #                       codemeta_out=test_data_path + "test-417.json-ld",
    #                       pretty=True,
    #                       missing=False,
    #                       readme_only=False)
        
    #     text_file = open(test_data_path + "test-417.json-ld", "r")
    #     data = text_file.read()
    #     text_file.close()
    #     json_content = json.loads(data)
    #     issue_tracker = json_content["issueTracker"]  # JSON is in Codemeta format
     
    #     #len(json_content["citation"]) 
    #     #codemeta category citation is now referencePublication
    #     assert issue_tracker == 'https://github.com/dgarijo/Widoco/issues' and len(json_content["referencePublication"]) > 0 and \
    #            len(json_content["name"]) > 0 and len(json_content["identifier"]) > 0 and \
    #            len(json_content["description"]) > 0 and len(json_content["readme"]) > 0 and \
    #            len(json_content["author"]) > 0 and len(json_content["buildInstructions"]) > 0 and \
    #            len(json_content["softwareRequirements"]) > 0 and len(json_content["programmingLanguage"]) > 0 and \
    #            len(json_content["keywords"]) > 0 and len(json_content["logo"]) > 0 and \
    #            len(json_content["license"]) > 0 and len(json_content["dateCreated"]) > 0
        
    #     os.remove(test_data_path + "test-417.json-ld")

    def test_issue_311(self):
        """Checks if Codemeta export has labels defined outside Codemeta"""
        somef_cli.run_cli(threshold=0.8,
                          ignore_classifiers=False,
                          repo_url=None,
                          doc_src=test_data_path + "repostatus-README.md",
                          in_file=None,
                          output=None,
                          graph_out=None,
                          graph_format="turtle",
                          codemeta_out=test_data_path + "test-repostatus-311.json-ld",
                          pretty=True,
                          missing=False)
        text_file = open(test_data_path + "test-repostatus-311.json-ld", "r")
        data = text_file.read()
        text_file.close()
        assert data.find("\"repoStatus\":") < 0
        os.remove(test_data_path + "test-repostatus-311.json-ld")

    def test_issue_150(self):
        """Codemeta export checks"""
        somef_cli.run_cli(threshold=0.8,
                          ignore_classifiers=False,
                          repo_url=None,
                          doc_src=test_data_path + "README-mapshaper.md",
                          local_repo=None,
                          in_file=None,
                          output=None,
                          graph_out=None,
                          graph_format="turtle",
                          codemeta_out=test_data_path + "test-150.json-ld",
                          pretty=True,
                          missing=False)
        text_file = open(test_data_path + "test-150.json-ld", "r")
        data = text_file.read()
        text_file.close()
        assert data.find(constants.CAT_ACKNOWLEDGEMENT) == -1
        os.remove(test_data_path + "test-150.json-ld")

    def test_issue_281(self):
        """Checks if missing categories are properly added to the output JSON, when required"""
        somef_cli.run_cli(threshold=0.8,
                          ignore_classifiers=False,
                          repo_url=None,
                          doc_src=test_data_path + "repostatus-README.md",
                          in_file=None,
                          output=test_data_path + "test-281.json",
                          graph_out=None,
                          graph_format="turtle",
                          codemeta_out=None,
                          pretty=True,
                          missing=True)
        text_file = open(test_data_path + "test-281.json", "r")
        data = text_file.read()
        text_file.close()
        assert data.find(constants.CAT_MISSING) > 0
        os.remove(test_data_path + "test-281.json")

    def test_issue_629(self):
        """Checks if citattion have news properties """
        # somef_cli.run_cli(threshold=0.8,
        #                   ignore_classifiers=False,
        #                   repo_url=None,
        #                   doc_src=None,
        #                   local_repo=test_data_repositories + "Widoco",
        #                   in_file=None,
        #                   output=test_data_path + "test_issue_629.json",
        #                   graph_out=None,
        #                   graph_format="turtle",
        #                   codemeta_out=None,
        #                   pretty=True,
        #                   missing=True)
        
        # with open(test_data_path + "test_issue_629.json", "r") as text_file:
        #     data = json.load(text_file) 

        # citation = data.get("citation", [])
        citation = self.json_content.get("citation", [])
        assert citation, "No 'citation' found in JSON"
        assert any(
            entry.get("result", {}).get("format") == "cff" and
            "doi" in entry.get("result", {}) and
            "title" in entry.get("result", {})
            for entry in citation
        ), "Citation.cff must have doi and title in the result"

        # os.remove(test_data_path + "test_issue_629.json")



    def test_issue_651(self):
        """Checks if keywords is in the missing categories because is empty"""
        somef_cli.run_cli(threshold=0.8,
                          ignore_classifiers=False,
                          repo_url=None,
                          doc_src=test_data_path + "README-panda.md",
                          in_file=None,
                          output=test_data_path + "test-651.json",
                          graph_out=None,
                          graph_format="turtle",
                          codemeta_out=None,
                          pretty=True,
                          missing=True)

        with open(test_data_path + "test-651.json", "r") as text_file:
            data = json.load(text_file)

        assert 'keywords' in data.get(constants.CAT_MISSING, []), "Keywords is not in CAT_MISSING" 
        os.remove(test_data_path + "test-651.json")

    def test_issue_745(self):
        """Checks whether all the items in license has a spdx_id"""
        somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            # repo_url="https://github.com/sunpy/sunpy",
                            repo_url=None,
                            local_repo=test_data_repositories + "sunpy",
                            doc_src=None,
                            in_file=None,
                            output=test_data_path + "test_issue_745.json",
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)
        
        text_file = open(test_data_path + "test_issue_745.json", "r")
        data = text_file.read()
        text_file.close()
        json_content = json.loads(data)

        licenses = json_content["license"]

        # print('---------------------------')
        # print(licenses)

        for i, license_entry in enumerate(licenses):
            assert "spdx_id" in license_entry["result"], f"Missing 'spdx_id' in license{i}"
            assert license_entry["result"]["spdx_id"], f"'spdx_id' empty in license {i}"
        
        os.remove(test_data_path + "test_issue_745.json")

    def test_issue_499(self):
        """Checks whether a repository correctly extracts assets from release"""
        
        # somef_cli.run_cli(threshold=0.8,
        #                 ignore_classifiers=False,
        #                 repo_url="https://github.com/dgarijo/Widoco",
        #                 local_repo=None,
        #                 doc_src=None,
        #                 in_file=None,
        #                 output=test_data_path + "test-499.json-ld",
        #                 graph_out=None,
        #                 graph_format="turtle",
        #                 codemeta_out= None,
        #                 pretty=True,
        #                 missing=False,
        #                 readme_only=False)
        
        # text_file = open(test_data_path + "test-499.json-ld", "r")
        # data = text_file.read()
        # text_file.close()
        # json_content = json.loads(data)

        assert "releases" in self.json_content, "Missing 'releases' key in JSON content"
        assert isinstance(self.json_content["releases"], list), "'releases' should be a list"

        release_1425 = None
        for release in self.json_content["releases"]:
            if release.get("result", {}).get("tag") == "v1.4.25":
                release_1425 = release
                break

        assert release_1425 is not None, "No release with tag 'v1.4.25' found"

        assets = release_1425.get("result", {}).get("assets", [])
        assert any(asset.get("name") == "widoco-1.4.25-jar-with-dependencies_JDK-11.jar" for asset in assets), \
            "Asset 'widoco-1.4.25-jar-with-dependencies_JDK-11.jar' not found in release v1.4.25"

        # os.remove(test_data_path + "test-499.json-ld")

    def test_issue_577(self):
        """Checks if there are idenfiers from Software Heritage in the README file"""
        somef_cli.run_cli(threshold=0.8,
                          ignore_classifiers=False,
                          repo_url=None,
                          doc_src=test_data_path + "README-widoco-swh.md",
                          in_file=None,
                          output=test_data_path + "test-577.json",
                          graph_out=None,
                          graph_format="turtle",
                          codemeta_out=None,
                          pretty=True,
                          missing=True)

        with open(test_data_path + "test-577.json", "r") as text_file:
            data = json.load(text_file)
      
        expected_values = {
            "https://doi.org/10.5281/zenodo.11093793",
            "https://archive.softwareheritage.org/swh:1:rev:fec66b89a4f4acb015a44c7f8cb671d49bec626a"
        }
        identifiers = data.get("identifier", [])
        found_values = set()
    
        for item in identifiers:
            value = item["result"]["value"]        
            found_values.add(value)

        for expected in expected_values:
            assert expected in found_values, f"Expected identifier not found: {expected}"

        os.remove(test_data_path + "test-577.json")


    def test_issue_580(self):
        """Checks if there are Project homepage in the readme file"""
        somef_cli.run_cli(threshold=0.8,
                          ignore_classifiers=False,
                          repo_url=None,
                          doc_src=test_data_path + "README-citation-file-format.md",
                          in_file=None,
                          output=test_data_path + "test-580.json",
                          graph_out=None,
                          graph_format="turtle",
                          codemeta_out=None,
                          pretty=True,
                          missing=True)

        with open(test_data_path + "test-580.json", "r") as text_file:
            data = json.load(text_file)
      
        found = False  
        homepage_entries = data.get("homepage", [])

        for item in homepage_entries:
            technique = item.get("technique")
            result = item.get("result", {})
            value = result.get("value")

            if technique == "regular_expression" and value == "https://citation-file-format.github.io":
                found = True
                break  

        assert found, "Expected homepage not found"

        os.remove(test_data_path + "test-580.json")

    def test_issue_653(self):
        """Checks if json from widoco repo has more than 30 releases"""
        assert len(self.json_content["releases"]) > 30, f"Expected more than 30 releases, found {len(self.json_content['release'])}"

    def test_not_recursive_folders(self):
        """
        Checks that build files in subfolders are ignored if they already exist in the root,
        and that duplicates do not appear in the results.
        pom.xml has been duplicated in docs/pom.xml
        """

        output_path = test_data_path + 'test_widoco_not_recursive_folders.json'

        somef_cli.run_cli(  threshold=0.8,
                            local_repo=test_data_repositories + "Widoco",
                            doc_src=None,
                            in_file=None,
                            output=output_path,
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)


        with open(output_path, "r") as f:
            json_content = json.load(f)

        build_files = [
            entry[constants.PROP_RESULT][constants.PROP_VALUE]
            for key in json_content
            for entry in json_content[key]
            if key == constants.CAT_HAS_BUILD_FILE
        ]

        # root
        assert any("pom.xml" in bf for bf in build_files), "The root pom.xml should be present"
        # No docs/pom.xml
        assert not any("docs/pom.xml" in bf for bf in build_files), "The pom.xml in docs/ should not be processed"
        assert len(build_files) == len(set(build_files)), "There should be no duplicate build files"


    def test_runtime_platform(self):
        """
        Checks that the runtime_platform information is correctly extracted from the project.
        """
        
        runtime_entries = [
            entry[constants.PROP_RESULT]
            for key in self.json_content
            for entry in self.json_content[key]
            if key == constants.CAT_RUNTIME_PLATFORM
        ]

        assert len(runtime_entries) > 0, "There should be at least one runtime_platform entry"

        found_java = any(
            entry.get("name") == "Java" and entry.get("value") == "Java: 1.8"
            for entry in runtime_entries
        )
        assert found_java, "Java runtime with value Java: 1.8 should be present"


    def test_issue_830(self):
        """Checks if citattion have identifiers """
        citation = self.json_content.get("citation", [])
        assert citation, "No 'citation' found in JSON"
        assert any(
            entry.get("result", {}).get("format") == "cff"
            and any(id.get("value") == "10.5281/zenodo.591294"
            for id in entry.get("result", {}).get("identifier", [])
        )
            for entry in citation
        ), "Citation.cff must have identifier id 10.5281/zenodo.591294"

    # @classmethod
    # def tearDownClass(cls):
    #     """delete temp file JSON just if all the test pass"""
    #     if os.path.exists(cls.json_file): 
    #         try:
    #             os.remove(cls.json_file)
    #             print(f"Deleted {cls.json_file}") 
    #         except Exception as e:
    #             print(f"Failed to delete {cls.json_file}: {e}")  

    def test_issue_862(self):
        """Checks if this repository does not gets stuck when labeling headers"""
        somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url=None,
                            local_repo=test_data_repositories + "componentInstaller",
                            doc_src=None,
                            in_file=None,
                            output=test_data_path + "test_issue_862.json",
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)
        
        text_file = open(test_data_path + "test_issue_862.json", "r")
        data = text_file.read()
        text_file.close()
        json_content = json.loads(data)

        assert "description" in json_content, "Missing 'description' property"
   
        assert len(json_content["description"]) > 0, "Description list is empty"
   
        first_desc = json_content["description"][0]["result"] 
        assert "value" in first_desc, "Missing 'value' in description result"
        assert first_desc["value"], "Description 'value' is empty"  
        
        os.remove(test_data_path + "test_issue_862.json")

    def test_issue_859(self):
        """Checks whether a repository without content works fine. Must have just some results from the API."""
        try:
            somef_cli.run_cli(threshold=0.8,
                        ignore_classifiers=False,
                        repo_url="https://github.com/shiningZZ/GU-CAFF",
                        local_repo=None,
                        doc_src=None,
                        in_file=None,
                        output=test_data_path + "test-859.json",
                        graph_out=None,
                        graph_format="turtle",
                        codemeta_out= None,
                        pretty=True,
                        missing=False,
                        readme_only=False)
        except requests.exceptions.ConnectionError:
            raise unittest.SkipTest("GitHub connection error (likely no token configured). "
                            "Run `somef configure` to set a GitHub token.")
        except process_repository.InsufficientTokenPermissions:
            raise unittest.SkipTest("Insufficient token permissions. Run `somef configure` (without -a) to set a token with proper scopes.")
        
        with open(test_data_path + "test-859.json", "r") as text_file: 
            json_content = json.load(text_file)

        assert "code_repository" in json_content 
        assert len(json_content["code_repository"]) > 0
        
        for key, entries in json_content.items(): 
            if isinstance(entries, list): 
                for entry in entries: 
                    assert entry.get("technique") == "GitHub_API", \
                    f"Unexpected technique {entry.get('technique')} in key {key}"

        os.remove(test_data_path + "test-859.json")


    def test_issue_723(self):
        """Checks if we exract the maintainers in the Codemeta output from the CODEOWNERS file. 
        But without -ai flag because requiere real requests to GitHub API and we want to avoid that in the tests. 
        """
        somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url=None,
                            local_repo=test_data_repositories + "tensorflow",
                            doc_src=None,
                            in_file=None,
                            output=test_data_path + "test_issue_723.json",
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)
        
        text_file = open(test_data_path + "test_issue_723.json", "r")
        data = text_file.read()
        text_file.close()
        json_content = json.loads(data)

        maintainers= json_content.get("maintainer", [])
        assert len(maintainers) == 10, f"Expected 10 maintainers, found {len(maintainers)}"
        usernames = [m.get("result", {}).get("username") for m in maintainers]
        assert "qqfish" in usernames, "Expected maintainer 'qqfish' not found" 
        assert "penpornk" in usernames, "Expected maintainer 'penpornk' not found"
        
        os.remove(test_data_path + "test_issue_723.json")

   
    def test_unify_json(self):
        """
        Checks that duplicated requirement entries extracted by different techniques
        are unified into a single item, preserving all complementary information
        (techniques, sources, and result fields).
        """

        output_path = test_data_path + 'test_widoco_unify.json'

        somef_cli.run_cli(  threshold=0.8,
                            local_repo=test_data_repositories + "Widoco",
                            doc_src=None,
                            in_file=None,
                            output=output_path,
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)


        with open(output_path, "r") as f:
            json_content = json.load(f)

        requirements = json_content.get(constants.CAT_REQUIREMENTS, [])
        # print(json.dumps(requirements, indent=2))

        unified_reqs = [ r for r in requirements if "You will need Java 1.8" in r["result"].get("value", "") ]
        assert unified_reqs, "There should be at least one unified Java requirement entry" 
        
        req = unified_reqs[0]
        assert set(req["technique"]) == {"code_parser", "header_analysis"},"Techniques should be merged from both extractors"

        os.remove(test_data_path + "test_widoco_unify.json")
       

    def test_unify_json_2(self):
        """
        Checks that duplicated requirement entries extracted by different techniques
        are unified into a single item, preserving all complementary information
        (techniques, sources, and result fields).
        """

        output_path = test_data_path + 'test_somef_unify.json'

        somef_cli.run_cli(  threshold=0.8,
                            local_repo=test_data_repositories + "somef_repo",
                            doc_src=None,
                            in_file=None,
                            output=output_path,
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)


        with open(output_path, "r") as f:
            json_content = json.load(f)

        documentation = json_content.get(constants.CAT_DOCUMENTATION, [])

        rtd_items = [
            d for d in documentation
            if d["result"].get("type") == "Url"
            and d["result"].get("format") == "readthedocs"
        ]

        assert len(rtd_items) == 1, "There should be exactly one unified ReadTheDocs documentation entry"

        rtd = rtd_items[0]

        assert rtd["result"]["value"] == "https://somef.readthedocs.io/", "The unified ReadTheDocs URL must be canonical"

        for d in documentation:
            if d["result"].get("type") == "Url":
                val = d["result"].get("value", "")
                assert val == "https://somef.readthedocs.io/", f"Unexpected non canonical ReadTheDocs URL found: {val}"


        os.remove(test_data_path + "test_somef_unify.json")


    def test_issue_1176_canonicalize_none_url(self):
        """Regression test for #1176: None must not break URL canonicalization."""
        self.assertIsNone(json_export.canonicalize_value(None, constants.URL))


    def test_issue_1176_unify_null_readme_url(self):
        """Regression test for #1176: a null readme_url from GitLab must not crash unify_results."""
        repo_data = {
            constants.CAT_README_URL: [
                {
                    constants.PROP_RESULT: {
                        constants.PROP_VALUE: None,
                        constants.PROP_TYPE: constants.URL,
                    },
                    "confidence": 1,
                    "technique": constants.TECHNIQUE_GITLAB_API,
                }
            ]
        }

        unified = json_export.unify_results(repo_data)

        self.assertEqual(len(unified[constants.CAT_README_URL]), 1)
        self.assertIsNone(
            unified[constants.CAT_README_URL][0][constants.PROP_RESULT][constants.PROP_VALUE]
        )

    
    def test_new_properties_citation_issue_935(self):
        """
        Checks that duplicated requirement entries extracted by different techniques
        are unified into a single item, preserving all complementary information
        (techniques, sources, and result fields).
        """

        output_path = test_data_path + 'test_new_properties_citation_issue_935.json'

        somef_cli.run_cli(  threshold=0.8,
                            local_repo=test_data_repositories + "somef_repo",
                            doc_src=None,
                            in_file=None,
                            output=output_path,
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)


        with open(output_path, "r") as f:
            json_content = json.load(f)

        citations = json_content.get(constants.CAT_CITATION, [])

       # We omit 'is_preferred_citation: False'.
       # we use just the flag is_preferred_citation: True to identify the preferred citation.
        software_entry = next(
            (cit for cit in citations if not cit["result"].get("is_preferred_citation") and 
            cit["result"].get("type") == "SoftwareApplication"),
            None
        )
        preferred_entry = next(
            (cit for cit in citations if str(cit["result"].get("is_preferred_citation")) == "True"),
            None
        )

        assert software_entry is not None, "Software citation (root) not found"
        sw_result = software_entry["result"]
        assert sw_result["title"] == 'SOMEF: Software metadata extraction framework'
        # assert sw_result["version"] == "0.1.0"
        assert "doi" not in sw_result or sw_result.get("doi") is None # it is in preferred (referencePublication) but not in the root

        assert preferred_entry is not None, "Preferred citation (article) not found"
        pref_result = preferred_entry["result"]
        assert pref_result["title"] == "A Framework for Creating Knowledge Graphs of Scientific Software Metadata"
        assert pref_result["doi"] == "10.1162/qss_a_00167"
        assert pref_result["journal"] == "Quantitative Science Studies"
        # assert "version" not in pref_result # it is in the root in citation but not in the preferred (referencePublication)

        versions = json_content.get(constants.CAT_VERSION, [])
        cff_version_entry = next(
            (v for v in versions if "CITATION.cff" in v.get("source", "")),
            None
        )

        # 2. Validamos que la versión existe en su nueva ubicación
        assert cff_version_entry is not None, "Version from CFF not found in global version field"
        assert cff_version_entry["result"]["value"] == "0.1.0"

        os.remove(test_data_path + "test_new_properties_citation_issue_935.json")


    @unittest.skipIf(os.getenv("CI") == "true", "Skipped in CI because it is already verified locally")
    @patch("somef.parser.codeowners_parser.enrich_user")
    def test_issue_gitlab_enrich_authors(self, mock_enrich_user):
        """Tests if a gitlab repository with codeowners file gets enriched with the information of the users in the codeowners file.
        This test is skipped in CI because it requires real requests to GitLab API and we want to avoid hitting the rate limit.
        The repository is downloaded from GitLab, but the user lookups (one request per codeowner)
        are mocked to avoid hitting the users API rate limit.
        """
        fake_users = {
            "dbeyer": {
                constants.PROP_CODEOWNERS_NAME: "Dirk Beyer",
                constants.PROP_CODEOWNERS_COMPANY: None,
                constants.PROP_CODEOWNERS_EMAIL: "dirk.beyer@sosy-lab.org",
            },
            "FrNecas": {
                constants.PROP_CODEOWNERS_NAME: "František Nečas",
                constants.PROP_CODEOWNERS_COMPANY: None,
                constants.PROP_CODEOWNERS_EMAIL: None,
            },
        }

        mock_enrich_user.side_effect = lambda username, *args, **kwargs: fake_users.get(username)


        output_file = test_data_path + "test-gitlab-reconcile.json"

        somef_cli.run_cli(threshold=0.8,
            ignore_classifiers=False,
            repo_url="https://gitlab.com/sosy-lab/benchmarking/fm-tools/",
            local_repo=None,
            doc_src=None,
            in_file=None,
            output=output_file,
            graph_out=None,
            graph_format="turtle",
            codemeta_out=None,
            pretty=True,
            missing=True,
            readme_only=False,
            reconcile_authors=True
        )

        with open(output_file, "r") as f: 
            json_content = json.load(f)

        maintainers = json_content.get(constants.CAT_MAINTAINER, [])
        self.assertTrue(len(maintainers) >= 2, "Expected at least two maintainers")

        first = maintainers[0].get("result", {})
        self.assertEqual(first.get("username"), "dbeyer")
        self.assertEqual(first.get("name"), "Dirk Beyer")
        self.assertEqual(first.get("email"), "dirk.beyer@sosy-lab.org")

        second = maintainers[1].get("result", {})
        self.assertEqual(second.get("username"), "FrNecas")
        self.assertEqual(second.get("name"), "František Nečas")

        os.remove(output_file)


    @unittest.skipIf(os.getenv("CI") == "true", "Skipped in CI because it is already verified locally")
    def test_issue_914(self):
        """
        Checks that somef can correctly handle and download a GitLab repository whose URL includes nested group/subgroup paths, 
        ensuring complex GitLab routes are processed without errors.
        """

        output_file = test_data_path + "test-issue-914.json"

        somef_cli.run_cli(threshold=0.8,
            ignore_classifiers=False,
            repo_url="https://gitlab.com/gitlab-org/frontend/playground/batch-issue-creator",
            local_repo=None,
            doc_src=None,
            in_file=None,
            output=output_file,
            graph_out=None,
            graph_format="turtle",
            codemeta_out=None,
            pretty=True,
            missing=True,
            readme_only=False,
            reconcile_authors=True
        )

        with open(output_file, "r") as f: 
            json_content = json.load(f)

        title = json_content.get(constants.CAT_FULL_TITLE, [])
        self.assertEqual(title[0].get("result", {}).get("value"), "batch-issue-creator")

        requirements = json_content.get(constants.CAT_REQUIREMENTS, [])
        self.assertEqual(requirements[0].get("result", {}).get("version"), "3.20.3")

        os.remove(output_file)


    def test_issue_886_bsd3(self):
        """Checks whether copyright holder are correctly extracted from BSD 3-Clause license text"""
        somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url=None,
                            local_repo=test_data_repositories + "captum",
                            doc_src=None,
                            in_file=None,
                            output=test_data_path + "test_issue_886_bsd3.json",
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)
        
        text_file = open(test_data_path + "test_issue_886_bsd3.json", "r")
        data = text_file.read()
        text_file.close()
        json_content = json.loads(data)

        copyright_entries = json_content[constants.CAT_COPYRIGHT]
        copy = copyright_entries[0]["result"]
        assert copy["value"] == "PyTorch team"
        assert copy["year"] == "2019"
        
        os.remove(test_data_path + "test_issue_886_bsd3.json")


    def test_issue_886_apache(self):
        """Checks whether copyright holder are correctly extracted from Apache license text"""
        somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url=None,
                            local_repo=test_data_repositories + "Widoco",
                            doc_src=None,
                            in_file=None,
                            output=test_data_path + "test_issue_886_apache.json",
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)
        
        text_file = open(test_data_path + "test_issue_886_apache.json", "r")
        data = text_file.read()
        text_file.close()
        json_content = json.loads(data)
        copyright_entries = json_content[constants.CAT_COPYRIGHT] 
        copy = copyright_entries[0]["result"]
        assert copy["value"] == "Daniel Garijo, Information Sciences Institute, USC."
        assert copy["year"] == "2016"
        os.remove(test_data_path + "test_issue_886_apache.json")


    def test_issue_955_license_consolidation(self):
        """Checks whether licenses are correctly consolidated and enriched with SPDX metadata"""
        output_path = test_data_path + "test_issue_955_license_consolidation.json"
        
        somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url=None,
                            local_repo=test_data_repositories + "Widoco",
                            doc_src=None,
                            in_file=None,
                            output=output_path,
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)
        
        with open(output_path, "r") as text_file:
            json_content = json.loads(text_file.read())
        
        assert constants.CAT_LICENSE in json_content
        license_entries = json_content[constants.CAT_LICENSE]
        
        assert len(license_entries) == 1
        
        license_res = license_entries[0]["result"]
        
        assert license_res["value"] == "Apache-2.0"
        assert license_res["spdx_id"] == "Apache-2.0"
        assert license_res["name"] == "Apache License 2.0"
        assert license_res["url"] == "https://spdx.org/licenses/Apache-2.0"
        assert license_res["identifier"] == "https://spdx.org/licenses/Apache-2.0"
        
        assert isinstance(license_entries[0]["technique"], list)
        assert "file_exploration" in license_entries[0]["technique"]
        assert "code_parser" in license_entries[0]["technique"]
        
        assert isinstance(license_entries[0]["source"], list)
        assert len(license_entries[0]["source"]) >= 2

        os.remove(output_path)

    def test_issue_953_publication_reconciliation(self):
        """Checks that citations are correctly extracted and reconciled from CFF and README."""

        output_path = test_data_path + "test_issue_953_publication_reconciliation.json"
        
        somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url=None,
                            local_repo=test_data_repositories + "somef_repo",
                            doc_src=None,
                            in_file=None,
                            output=output_path,
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)
        
        with open(output_path, "r") as text_file:
            json_content = json.loads(text_file.read())
        
        citations = json_content[constants.CAT_CITATION]

        assert constants.CAT_CITATION in json_content, "Missing citation field in JSON"
        citations = json_content[constants.CAT_CITATION]
        assert len(citations) == 3, f"Expected 3 citations, but found {len(citations)}"

        software_cit = next((c for c in citations if c["result"]["type"] == "SoftwareApplication"), None)
        # this is the root in the citation.cff. It is not the preferred
        assert software_cit is not None, "SoftwareApplication citation not found"
        assert software_cit["result"]["title"] == "SOMEF: Software metadata extraction framework"
        assert len(software_cit["result"]["author"]) == 9 

        # This is the preferred. It's a schoplarly article 
        article_cit = next((c for c in citations if c["result"].get("doi") == "10.1162/qss_a_00167"), None)
        assert article_cit is not None, "Preferred citation (ScholarlyArticle) not found"
        assert article_cit["result"]["type"] == "ScholarlyArticle"
        assert article_cit["result"]["journal"] == "Quantitative Science Studies"

        bibtex_cit = next((c for c in citations if c["result"].get("doi") == "10.1109/BigData47090.2019.9006447"), None)
        assert bibtex_cit is not None, "Bibtex citation (Text_excerpt) not found"
        assert bibtex_cit["result"]["format"] == "bibtex"
        assert bibtex_cit["result"]["year"] == "2019"

        os.remove(output_path)


    def test_issue_reconciliation_workloop(self):
        """Checks that key metadata is correctly extracted and reconciled from codemeta.json and README. 
        Issue with canolicalization ofvalues"""

        output_path = test_data_path + "test_issue_reconciliation_workloopr.json"
        
        somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url=None,
                            local_repo=test_data_repositories + "workloopr",
                            doc_src=None,
                            in_file=None,
                            output=output_path,
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)
        
        with open(output_path, "r") as text_file:
            json_content = json.loads(text_file.read())
        
        assert constants.CAT_AUTHORS in json_content
        authors = json_content[constants.CAT_AUTHORS]
        assert len(authors) == 2
        author_names = [a["result"]["value"] for a in authors]
        assert "Vikram B. Baliga" in author_names
        assert "Shreeram Senthivasan" in author_names

        assert constants.CAT_INSTALLATION in json_content
        installation = json_content[constants.CAT_INSTALLATION]
        assert any("devtools::install_github" in i["result"]["value"] for i in installation)

        assert constants.CAT_CITATION in json_content
        citations = json_content[constants.CAT_CITATION]
        # print(citations)
        assert any("workloopR" in c["result"]["value"] for c in citations)

        os.remove(output_path)
        

    
    def test_issue_reconciliation_cropwater(self):
        """Checks that key metadata is correctly extracted and reconciled from codemeta.json and README. 
        Issue with canolicalization ofvalues"""

        output_path = test_data_path + "test_issue_reconciliation_cropwater.json"
        
        somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url=None,
                            local_repo=test_data_repositories + "cropwater",
                            doc_src=None,
                            in_file=None,
                            output=output_path,
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)
        
        with open(output_path, "r") as text_file:
            json_content = json.loads(text_file.read())
        
        assert constants.CAT_AUTHORS in json_content
        authors = json_content[constants.CAT_AUTHORS]
        assert len(authors) == 5
        author_names = [a["result"]["value"] for a in authors]
        assert "Gabriel Constantino Blain" in author_names
        assert "Adam H. Sparks" in author_names


        assert constants.CAT_INSTALLATION in json_content
        installation = json_content[constants.CAT_INSTALLATION]
        assert any("gabrielblain/CropWaterBalance" in i["result"]["value"] for i in installation)

        assert constants.CAT_LICENSE in json_content
        licenses = json_content[constants.CAT_LICENSE]
        spdx = next((l for l in licenses if l["result"].get("spdx_id") == "MIT"), None)
        assert spdx is not None, "MIT license not found"

        assert constants.CAT_DESCRIPTION in json_content

        os.remove(output_path)


    def test_issue_980_reconciliation_requirements(self):
        """Checks that requirements with the same name and version are correctly reconciled
        into a single entry merging sources, even when their raw values are not the same
        (ej. 'pracma (>= 2.0.7)' vs 'pracma==>= 2.0.7')."""

        output_path = test_data_path + "test_issue_980_reconciliation_requirements.json"
        
        somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url=None,
                            local_repo=test_data_repositories + "ggstatsplot",
                            doc_src=None,
                            in_file=None,
                            output=output_path,
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)
        
        with open(output_path, "r") as text_file:
            json_content = json.loads(text_file.read())

        requirements = json_content[constants.CAT_REQUIREMENTS]
        # print(requirements)

        seen_keys = [(r["result"]["name"], r["result"].get("version", "")) for r in requirements]
        unique_keys = set(seen_keys)

        assert len(seen_keys) == len(unique_keys), (
            f"Duplicate requirements found: "
            f"{[k for k in unique_keys if seen_keys.count(k) > 1]}"
        )

        os.remove(output_path)

    def test_issue_487_short_descriptions(self):
        """Checks that descriptions with less than 5 words are filtered out from the output."""
        somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url=None,
                            local_repo=test_data_repositories + "sunpy_short_desc",
                            doc_src=None,
                            in_file=None,
                            output=test_data_path + "test_issue_487_short_descriptions.json",
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)
        
        text_file = open(test_data_path + "test_issue_487_short_descriptions.json", "r")
        data = text_file.read()
        text_file.close()
        json_content = json.loads(data)

        descriptions = json_content[constants.CAT_DESCRIPTION]
      
        # assert all(len(d[constants.PROP_RESULT][constants.PROP_VALUE].split()) >= 5
        #        for d in descriptions if isinstance(d[constants.PROP_RESULT][constants.PROP_VALUE], str)), \
        # f"Found descriptions with less than 5 words: {descriptions}"
        pyproject_descriptions = [d for d in descriptions if "pyproject.toml" in d.get("source", "")]
        assert len(pyproject_descriptions) >= 1, f"Short description from pyproject.toml was incorrectly filtered: {descriptions}"

        # descriptions from README should have >= 5 words. But rest of files can have short descriptions.
        readme_descriptions = [d for d in descriptions if "readme" in d.get("source", "").lower()]
        assert all(len(d[constants.PROP_RESULT][constants.PROP_VALUE].split()) >= 5
                for d in readme_descriptions if isinstance(d[constants.PROP_RESULT][constants.PROP_VALUE], str)), \
            f"Found short descriptions from README that should have been filtered: {readme_descriptions}"
        
        os.remove(test_data_path + "test_issue_487_short_descriptions.json")


    def test_issue_770(self):
        """ Test that ensures OS/platform information is extracted from headers"""

        output_path = test_data_path + "test_issue_770.json"
        somef_cli.run_cli(threshold=0.8,
                          ignore_classifiers=False,
                          repo_url=None,
                          doc_src=test_data_path + "README-os-platforms.md",
                          in_file=None,
                          output=output_path,
                          graph_out=None,
                          graph_format="turtle",
                          codemeta_out=None,
                          pretty=True,
                          missing=True,
                          readme_only=False)
        
        with open(output_path, "r") as text_file:
            json_content = json.loads(text_file.read())
            
        platforms = json_content[constants.CAT_RUNTIME_PLATFORM]
        values = [p[constants.PROP_RESULT][constants.PROP_VALUE] for p in platforms]
        assert any("Windows" in v for v in values)
        assert any("Linux" in v or "Ubuntu" in v for v in values)
        assert any("macOS" in v for v in values)
        assert any("Docker" in v for v in values)
        assert any("Conda" in v for v in values)

        os.remove(test_data_path + "test_issue_770.json")

    def test_issue_634_header_license(self):
        """
        Checks that a license mentioned in a README header is resolved to SPDX and merged with other license entries into a single unified entry.
        """

        output_path = test_data_path + "test_issue_634_header_license.json"
        
        somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url=None,
                            local_repo=test_data_repositories + "mira",
                            doc_src=None,
                            in_file=None,
                            output=output_path,
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)
        
        with open(output_path, "r") as text_file:
            json_content = json.loads(text_file.read())

        licenses = json_content[constants.CAT_LICENSE]
        # print(licenses)
        assert len(licenses) == 1, f"Expected just a merged license entry, found {len(licenses)}: {licenses}"

        result = licenses[0][constants.PROP_RESULT]

        assert result.get(constants.PROP_SPDX_ID) == "Apache-2.0", f"Expected spdx_id 'Apache-2.0', got: {result.get(constants.PROP_SPDX_ID)}"

        techniques = licenses[0].get("technique", [])
        assert "header_analysis" in techniques, f"Expected 'header_analysis' in techniques, got: {techniques}"

        os.remove(output_path)

    def test_issue_533_choosealicense_badge(self):
        """
        Checks that a license badge with a choosealicense.com URL is detected and resolved to SPDX.
        """
        output_path = test_data_path + "test_issue_533_choosealicense_badge.json"

        somef_cli.run_cli(threshold=0.8,
                            ignore_classifiers=False,
                            repo_url=None,
                            local_repo=None,
                            doc_src=test_data_path + "README-manim.md",
                            in_file=None,
                            output=output_path,
                            graph_out=None,
                            graph_format="turtle",
                            codemeta_out=None,
                            pretty=True,
                            missing=False,
                            readme_only=False)

        with open(output_path, "r") as f:
            json_content = json.loads(f.read())

        licenses = json_content.get(constants.CAT_LICENSE, [])

        mit_license = next(
            (l for l in licenses if l[constants.PROP_RESULT].get(constants.PROP_SPDX_ID) == "MIT"),
            None
        )
        assert mit_license is not None, f"Expected a MIT license resolved from choosealicense.com badge, got: {licenses}"

        techniques = mit_license.get("technique", [])
        assert constants.TECHNIQUE_REGULAR_EXPRESSION in techniques, f"Expected 'regular_expressions' in techniques, got: {techniques}"
        
        os.remove(output_path)
        
    def test_issue_1050(self):
        """citation.cff yaml parsing with unescaped quotes in abstract should not crash"""
        somef_cli.run_cli(threshold=0.8,
                        ignore_classifiers=False,
                        repo_url=None,
                        local_repo=test_data_repositories + "nemo",
                        output=test_data_path + "test_issue_1050.json",
                        pretty=True,
                        readme_only=False)


        with open(test_data_path + "test_issue_1050.json") as f:
            json_content = json.load(f)

        cff_entries = [
            c for c in json_content.get(constants.CAT_CITATION, [])
            if "CITATION.cff" in c.get("source", "")
        ]
        assert len(cff_entries) > 0, "CITATION.cff not found in citations"
        
        cff_entry = json_content[constants.CAT_CITATION][0]["result"]
        assert cff_entry.get("title") == "NEMO: A Stellar Dynamics Toolbox"
        assert cff_entry.get("type") == "SoftwareApplication"

        cff_authors = cff_entry.get("author", [])
        assert len(cff_authors) == 3
        orcid_urls = [a.get("url") for a in cff_authors]
        assert all(u and u.startswith("https://orcid.org/") for u in orcid_urls)

        os.remove(test_data_path + "test_issue_1050.json")

