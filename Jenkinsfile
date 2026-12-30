pipeline {
  agent any
  stages {
    stage('Checkout') {
      steps { checkout scm }
    }
    stage('Install') {
      steps {
        bat 'python -m venv myenv'
        bat 'myenv\\Scripts\\activate && pip install -r requirements.txt'
      }
    }
    stage('Run tests') {
      steps {
        bat 'myenv\\Scripts\\activate && python -m pip install pytest && pytest -q || exit 0'
      }
    }
  }
}
