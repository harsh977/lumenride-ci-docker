pipeline {
    agent any

    stages {

        stage('Pre-check Docker') {
            steps {
                script {
                    echo "Checking if Docker is installed..."
                    // On Windows, use 'bat' instead of 'sh'
                    def dockerStatus = bat(
                        script: 'docker --version',
                        returnStatus: true
                    )
                    if (dockerStatus != 0) {
                        error("Docker NOT installed or not in PATH! Failing pipeline.")
                    }
                    echo "Docker is installed."
                }
            }
        }

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                // Use bat for Windows commands
                bat '''
                docker build -t lumenride-svc:1 .
                '''
            }
        }

        stage('Run Container') {
            steps {
                script {
                    echo "Stopping any previous container (if exists)..."
                    // Don't fail if container doesn't exist
                    bat '''
                    docker rm -f lumenride-svc-container 2>NUL || echo No existing container to remove
                    '''

                    echo "Starting new container on port 12056..."
                    bat '''
                    docker run -d --name lumenride-svc-container -p 12056:12056 lumenride-svc:1
                    '''
                }
            }
        }
    }

    post {
        success {
            echo "Pipeline completed successfully. LumenRide service is running on port 12056."
        }
        failure {
            echo "Pipeline failed. Check logs."
        }
    }
}
