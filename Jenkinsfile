pipeline {
    agent any

    environment {
        APP_SERVER = '172.31.39.0'
    }

    stages {
        stage('Install') {
            steps {
                sh 'python3 -m venv venv && venv/bin/pip install -r requirements.txt'
            }
        }

        stage('Test') {
            steps {
                sh 'venv/bin/pytest -v'
            }
        }

        stage('Deploy') {
            steps {
                withCredentials([sshUserPrivateKey(credentialsId: 'app-server-ssh',
                                                   keyFileVariable: 'SSH_KEY',
                                                   usernameVariable: 'SSH_USER')]) {
                    sh '''
                        scp -i "$SSH_KEY" -o StrictHostKeyChecking=accept-new \
                            app.py requirements.txt "$SSH_USER@$APP_SERVER:/opt/flask-app/"

                        ssh -i "$SSH_KEY" -o StrictHostKeyChecking=accept-new "$SSH_USER@$APP_SERVER" '
                            cd /opt/flask-app &&
                            python3 -m venv venv &&
                            venv/bin/pip install -q -r requirements.txt gunicorn &&
                            sudo systemctl restart flask-app
                        '
                    '''
                }
            }
        }

        stage('Smoke Test') {
            steps {
                sh 'sleep 3 && curl -fsS http://$APP_SERVER/health'
            }
        }
    }

    post {
        success { echo 'Deployed successfully!' }
        failure { echo 'Pipeline failed - check the stage that is red.' }
    }
}
