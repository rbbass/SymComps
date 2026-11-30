clear
j = 1i;

a = -0.5+j*sqrt(3)/2;

A = [1 1 1; 1 a^2 a; 1 a a^2];

Vstart = [480 480 480];     % RMS |Va|, |Vb|, |Vc|
thetastart = [0 240 120];   % zero sequ arise if sum not equal to 0

Vstop = [481 190 120];      % start and stop values cannot be equal
thetastop = [30 245 105];     

step = 60;

Vmags_abc_steps = [Vstart(1):(Vstop(1)-Vstart(1))/(step-1):Vstop(1);...
    Vstart(2):(Vstop(2)-Vstart(2))/(step-1):Vstop(2);... 
    Vstart(3):(Vstop(3)-Vstart(3))/(step-1):Vstop(3)];        % RMS |Va|, |Vb|, |Vc|
theta_abc_steps = [thetastart(1):(thetastop(1)-thetastart(1))/(step-1):thetastop(1);...
    thetastart(2):(thetastop(2)-thetastart(2))/(step-1):thetastop(2);... 
    thetastart(3):(thetastop(3)-thetastart(3))/(step-1):thetastop(3)];          % degrees, ABC sequence

for n = 1:step

Vmags_abc = [Vmags_abc_steps(1,n); Vmags_abc_steps(2,n); Vmags_abc_steps(3,n)];
theta_abc = [theta_abc_steps(1,n); theta_abc_steps(2,n); theta_abc_steps(3,n)]; 
    
thetar_abc = theta_abc*pi()/180;    % radians

Vabc = Vmags_abc.*exp(j.*thetar_abc);

V012a = inv(A)*Vabc;                % Phase 'a' sequence components

V012 = [V012a(1) V012a(1) V012a(1);... 
    V012a(2) V012a(2)*a^2 V012a(2)*a;...
    V012a(3) V012a(3)*a V012a(3)*a^2];

% Plot Va, Vb, Vc
ang = zeros(3,2);
ang(:,2) = thetar_abc;
mag = zeros(3,2);
mag(:,2) = Vmags_abc;

polar([0 0],[0 480],'w')    % Dummy plot to hold coords const
hold on

polar(ang(1,:),mag(1,:),'kd-')
polar(ang(2,:),mag(2,:),'rd-')
polar(ang(3,:),mag(3,:),'bd-')

% Plot V0a, V0b, V0c (zero sequence phasors)
ang(:,2) = angle(round(V012(1,:)));
mag(:,2) = abs(V012(1,:));

polar(ang(1,:),mag(1,:),'go-') % 'b' & 'c' redundant

% Plot V1a, V1b, V1c (positive sequence phasors)
ang(:,2) = angle(round(V012(2,:)));
mag(:,2) = abs(V012(2,:));

polar(ang(1,:),mag(1,:),'k+:')
polar(ang(2,:),mag(2,:),'r+:')
polar(ang(3,:),mag(3,:),'b+:')

% Plot V2a, V2b, V2c (negative sequence phasors)
ang(:,2) = angle(round(V012(3,:)));
mag(:,2) = abs(V012(3,:));

polar(ang(1,:),mag(1,:),'kp-.')
polar(ang(2,:),mag(2,:),'rp-.')
polar(ang(3,:),mag(3,:),'bp-.')

hold off

pause(0.25)
end
