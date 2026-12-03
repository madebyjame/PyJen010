pipeline {
    agent any

    triggers {
        githubPush()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build') {
            steps {
                sh 'python3 --version'
                sh 'python3 -m py_compile calculator.py test_calculator.py'
            }
        }

        stage('Test') {
            steps {
                sh 'python3 -m unittest -v test_calculator.py'
            }
        }

        stage('Deploy') {
            steps {
                sh 'mkdir -p /var/jenkins_home/deploy/PyJen010'
                sh 'cp calculator.py /var/jenkins_home/deploy/PyJen010/'
                sh 'cd /var/jenkins_home/deploy/PyJen010 && printf "10\n5\n" | python3 calculator.py'
            }
        }
    }

    post {
        success {
            echo 'Build, test and deploy completed'
        }
        failure {
            echo 'Pipeline failed'
        }
    }
}
