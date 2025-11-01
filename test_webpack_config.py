"""
Test webpack configuration for WebAssembly support.
"""
import os
import json


def test_webpack_config_exists():
    """Test that webpack.config.js exists."""
    webpack_config = os.path.join(os.path.dirname(__file__), 'webpack.config.js')
    assert os.path.exists(webpack_config), "webpack.config.js should exist"


def test_package_json_has_webpack():
    """Test that package.json includes webpack dependencies."""
    package_json_path = os.path.join(os.path.dirname(__file__), 'package.json')
    assert os.path.exists(package_json_path), "package.json should exist"
    
    with open(package_json_path, 'r') as f:
        package_data = json.load(f)
    
    # Check that webpack is in devDependencies
    dev_deps = package_data.get('devDependencies', {})
    assert 'webpack' in dev_deps, "webpack should be in devDependencies"
    assert 'webpack-cli' in dev_deps, "webpack-cli should be in devDependencies"


def test_webpack_workflow_has_wasm_step():
    """Test that webpack.yml workflow includes wasm-pack build step."""
    workflow_path = os.path.join(
        os.path.dirname(__file__), 
        '.github', 
        'workflows', 
        'webpack.yml'
    )
    assert os.path.exists(workflow_path), "webpack.yml workflow should exist"
    
    with open(workflow_path, 'r') as f:
        workflow_content = f.read()
    
    # Check for key elements in the wasm-pack build step
    assert 'wasm-pack' in workflow_content, "workflow should mention wasm-pack"
    assert 'index.wasm' in workflow_content, "workflow should check for index.wasm"
    assert 'native' in workflow_content, "workflow should reference native directory"
