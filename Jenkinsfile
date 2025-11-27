pipeline {
    agent any

    stages {

        stage('Pre-check Docker') {
            steps {
                script {
                    echo "Checking if Docker is installed..."
                    def dockerVersion = sh(script: "docker --version", returnStatus: true)
                    if (dockerVersion != 0) {
                        error("Docker NOT installed! Failing pipeline.")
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
                sh """
                docker build -t lumenride-svc:1 .
                """
            }
        }

        stage('Run Container') {
            steps {
                script {
                    echo "Stopping any previous container..."
                    sh "docker rm -f lumenride-svc-container || true"

                    echo "Starting new container..."
                    sh """
                    docker run -d --name lumenride-svc-container -p 12056:12056 lumenride-svc:1
                    """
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
