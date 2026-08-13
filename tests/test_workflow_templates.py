import pathlib


RAW_TEMPLATE = pathlib.Path('.github/workflow-templates/add_issue_to_project_raw.yml')


def test_add_issue_to_project_uses_organization_lookup():
    content = RAW_TEMPLATE.read_text()
    get_project_step = content.split('      - name: Add issue to project')[0]
    assert 'query($organization: String!, $number: Int!)' in get_project_step
    assert 'organization(login: $organization)' in get_project_step
    assert '-f organization=$ORGANIZATION' in get_project_step
    assert ".data.organization.projectV2.id" in get_project_step
    assert 'user(login:' not in get_project_step
