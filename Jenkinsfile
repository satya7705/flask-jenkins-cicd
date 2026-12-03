pipeline {
    agent any

    stages {
        stage('Install') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }
        stage('Test') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest -v
                '''
            }
        }
    }

    post {
        success { echo '✅ Build PASSED - code is good' }
        failure { echo '❌ Build FAILED - check the logs' }
    }
}
