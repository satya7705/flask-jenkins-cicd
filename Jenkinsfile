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
                        RELEASE=/opt/flask-app/releases/$BUILD_NUMBER
                        SSH_OPTS="-i $SSH_KEY -o StrictHostKeyChecking=accept-new"

                        ssh $SSH_OPTS $SSH_USER@$APP_SERVER "mkdir -p $RELEASE"

                        scp $SSH_OPTS app.py requirements.txt $SSH_USER@$APP_SERVER:$RELEASE/

                        ssh $SSH_OPTS $SSH_USER@$APP_SERVER "
                            cd $RELEASE &&
                            python3 -m venv venv &&
                            venv/bin/pip install -q -r requirements.txt gunicorn &&
                            ln -sfn $RELEASE /opt/flask-app/current &&
                            sudo systemctl restart flask-app &&
                            cd /opt/flask-app/releases && ls -1t | tail -n +6 | xargs -r rm -rf
                        "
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
